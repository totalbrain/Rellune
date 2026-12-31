import unittest

from rellune_importer import ImportPipeline, ReferenceFixtureAdapter, VirtualProviderAdapter


class ImportPipelineTests(unittest.TestCase):
    def test_virtual_reference_is_opt_in(self):
        self.assertNotIn("virtual", ImportPipeline().adapters)
        reference = ReferenceFixtureAdapter()
        self.assertIs(VirtualProviderAdapter, ReferenceFixtureAdapter)
        self.assertFalse(hasattr(reference, "source_adapter"))
        self.assertIn("virtual", ImportPipeline(include_reference=True).adapters)

    def test_virtual_provider_isolated_from_chatgpt_provider_identity(self):
        document = [{
            "id": "virtual-chat-1",
            "title": "Reference fixture",
            "graph": [
                {"id": "root", "parent_id": None, "children": ["u"], "message": None},
                {"id": "u", "parent_id": "root", "message": {
                    "id": "virtual-m-1", "role": "user",
                    "parts": [{"kind": "text", "value": "reference content"}],
                }},
            ],
        }]

        pipeline = ImportPipeline(adapters=[ReferenceFixtureAdapter()])
        summary = pipeline.import_document("virtual", document)

        self.assertEqual(summary.status, "completed")
        self.assertEqual(summary.provider, "virtual")
        conversation = pipeline.archive.conversations[0]
        self.assertEqual(conversation.provider, "virtual")
        self.assertEqual(conversation.extensions["virtual"]["contract"], "provider-neutral-reference-v1")
        self.assertNotIn("chatgpt", str(conversation.extensions).lower())
        self.assertEqual(pipeline.archive.provenance[0].provider, "virtual")
        self.assertEqual(pipeline.validate(), [])

    def test_virtual_provider_parses_legacy_messages_without_provider_fields(self):
        document = {
            "conversations": [{
                "id": "virtual-legacy-1",
                "title": "Legacy generic fixture",
                "messages": [
                    {"id": "m-1", "role": "user", "parts": [{"kind": "text", "value": "hello"}]},
                    {"id": "m-2", "role": "assistant", "parts": [{"kind": "text", "value": "world"}]},
                ],
            }],
            "manifest": {"source": "synthetic"},
        }

        pipeline = ImportPipeline(adapters=[ReferenceFixtureAdapter()])
        summary = pipeline.import_document("virtual", document)

        self.assertEqual(summary.status, "completed")
        conversation = pipeline.archive.conversations[0]
        self.assertEqual(len(conversation.messages), 2)
        self.assertEqual([part.value for part in conversation.messages[0].content], ["hello"])
        self.assertNotIn("chatgpt", str(conversation).lower())

    def test_chatgpt_mapping_is_normalized_and_preserves_unknown_role(self):
        document = [{
            "id": "chat-1",
            "title": "A sanitized chat",
            "create_time": "2026-01-01T10:00:00Z",
            "mapping": {
                "root": {"message": None},
                "u": {"parent": "root", "message": {"id": "m-u", "author": {"role": "user"}, "content": {"parts": ["hello"]}, "create_time": "2026-01-01T10:00:01Z"}},
                "x": {"parent": "u", "message": {"id": "m-x", "author": {"role": "model"}, "content": {"parts": ["reply"]}}},
            },
        }]
        pipeline = ImportPipeline()
        summary = pipeline.import_document("chatgpt", document)

        self.assertEqual(summary.status, "completed")
        self.assertEqual(summary.conversations_imported, 1)
        conversation = pipeline.archive.conversations[0]
        self.assertEqual([m.role for m in conversation.messages], ["user", "unknown"])
        self.assertEqual(conversation.messages[1].source_role, "model")
        self.assertTrue(any("unmapped message role" in warning for warning in summary.warnings))
        self.assertEqual(pipeline.validate(), [])

    def test_grok_repeat_import_is_idempotent(self):
        document = {"conversations": [{"conversation_id": "g-1", "name": "Grok chat", "messages": [{"message_id": "m-1", "role": "user", "text": "hi"}]}]}
        pipeline = ImportPipeline()

        first = pipeline.import_document("grok", document)
        second = pipeline.import_document("grok", document)

        self.assertEqual(first.conversations_imported, 1)
        self.assertEqual(second.conversations_imported, 0)
        self.assertEqual(second.conversations_duplicate, 1)
        self.assertEqual(len(pipeline.archive.conversations), 1)

    def test_archive_level_shape_error_is_reported(self):
        pipeline = ImportPipeline()
        summary = pipeline.import_document("chatgpt", {"not": "an array"})

        self.assertEqual(summary.status, "failed")
        self.assertTrue(summary.failures)
        self.assertEqual(len(pipeline.archive.conversations), 0)

    def test_chatgpt_graph_and_multimodal_parts_are_preserved(self):
        document = [{
            "conversation_id": "chat-graph",
            "title": "Graph fixture",
            "mapping": {
                "root": {"message": None},
                "u": {
                    "parent": "client-created-root",
                    "children": ["a", "b"],
                    "message": {
                        "id": "m-u",
                        "parent": "client-created-root",
                        "author": {"role": "user"},
                        "content": {"content_type": "multimodal_text", "parts": [
                            "look at this",
                            {"content_type": "image_asset_pointer", "asset_pointer": "sediment://file-1", "mime_type": "image/png"},
                        ]},
                    },
                },
                "a": {"parent": "u", "message": {
                    "id": "m-a", "author": {"role": "assistant"},
                    "content": {"content_type": "text", "parts": ["first branch"]},
                }},
                "b": {"parent": "u", "message": {
                    "id": "m-b", "author": {"role": "assistant"},
                    "content": {"content_type": "text", "parts": ["second branch"]},
                }},
            },
        }]

        pipeline = ImportPipeline()
        summary = pipeline.import_document("chatgpt", document)

        self.assertEqual(summary.status, "completed")
        conversation = pipeline.archive.conversations[0]
        self.assertEqual(len(conversation.messages), 3)
        user = next(message for message in conversation.messages if message.source_id == "m-u")
        first = next(message for message in conversation.messages if message.source_id == "m-a")
        second = next(message for message in conversation.messages if message.source_id == "m-b")
        self.assertIsNone(user.parent_message_id)
        self.assertEqual(first.parent_message_id, user.local_id)
        self.assertEqual(second.parent_message_id, user.local_id)
        self.assertEqual([part.kind for part in user.content], ["text", "image"])
        self.assertEqual(user.content[1].source_metadata["asset_pointer"], "sediment://file-1")
        graph = conversation.extensions["chatgpt"]["mapping_graph"]
        self.assertEqual(len(graph), 4)
        user_node = next(node for node in graph if node["node_id"] == "u")
        self.assertEqual(user_node["root_sentinel"], "client-created-root")
        self.assertEqual(user_node["inferred_children"], ["a", "b"])
        self.assertEqual(pipeline.validate(), [])


if __name__ == "__main__":
    unittest.main()

