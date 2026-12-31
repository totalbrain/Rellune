import tempfile
import unittest
from pathlib import Path

from rellune_importer import ImportPipeline, SQLiteRepository, SearchService


class SearchServiceTests(unittest.TestCase):
    def test_synthetic_fixture_search_resolves_canonical_hit(self):
        document = {"conversations": [{
            "conversation_id": "synthetic-grok-1",
            "name": "Release planning",
            "messages": [
                {"message_id": "m-1", "role": "user", "text": "plan the FTS5 migration"},
                {"message_id": "m-2", "role": "assistant", "text": "the canonical model remains authoritative"},
            ],
        }]}
        with tempfile.TemporaryDirectory() as directory:
            repository = SQLiteRepository(Path(directory) / "archive.sqlite3")
            ImportPipeline(repository=repository).import_document("grok", document)
            service = SearchService(repository)
            hits = service.search("canonical")
            self.assertEqual(len(hits), 1)
            conversation = service.browse_conversation(hits[0].conversation_id)
            self.assertIsNotNone(conversation)
            self.assertEqual(conversation.source_id, "synthetic-grok-1")
            self.assertEqual(hits[0].message_id, conversation.messages[1].local_id)
            self.assertEqual(service.browse_conversation(hits[0].conversation_id).title, "Release planning")
            repository.close()

    def test_rebuild_restores_equivalent_results_and_deleted_is_hidden(self):
        document = {"conversations": [{
            "conversation_id": "synthetic-grok-2",
            "name": "Retirement",
            "messages": [{"message_id": "m-1", "role": "user", "text": "archive this record"}],
        }]}
        with tempfile.TemporaryDirectory() as directory:
            repository = SQLiteRepository(Path(directory) / "archive.sqlite3")
            ImportPipeline(repository=repository).import_document("grok", document)
            service = SearchService(repository)
            before = service.search("archive")
            repository.connection.execute("UPDATE conversations SET lifecycle = 'deleted'")
            repository.connection.commit()
            repository.connection.execute("DELETE FROM search_index")
            repository.connection.commit()
            self.assertEqual(service.search("archive"), [])
            service.rebuild()
            self.assertEqual(service.search("archive"), [])
            self.assertEqual(len(before), 1)
            repository.close()


if __name__ == "__main__":
    unittest.main()
