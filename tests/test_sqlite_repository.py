import tempfile
import unittest
from pathlib import Path

from rellune_importer import ImportPipeline, SQLiteRepository


class SQLiteRepositoryTests(unittest.TestCase):
    def test_import_survives_repository_reopen(self):
        document = {
            "conversations": [{
                "conversation_id": "g-1",
                "name": "Persistent chat",
                "messages": [{"message_id": "m-1", "role": "user", "text": "hello"}],
            }]
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "archive.sqlite3"
            repository = SQLiteRepository(path)
            summary = ImportPipeline(repository=repository).import_document("grok", document)
            self.assertEqual(summary.conversations_imported, 1)
            self.assertEqual(repository.count_conversations(), 1)
            repository.close()

            reopened = SQLiteRepository(path)
            conversation = reopened.get_conversation(
                reopened.load_archive().conversations[0].local_id
            )
            self.assertIsNotNone(conversation)
            self.assertEqual(conversation.title, "Persistent chat")
            self.assertEqual(conversation.messages[0].content[0].value, "hello")
            self.assertEqual(reopened.connection.execute("SELECT COUNT(*) FROM import_runs").fetchone()[0], 1)
            reopened.close()

    def test_repository_import_is_idempotent(self):
        document = {"conversations": [{
            "conversation_id": "g-1",
            "messages": [{"message_id": "m-1", "role": "user", "text": "hello"}],
        }]}
        with tempfile.TemporaryDirectory() as directory:
            repository = SQLiteRepository(Path(directory) / "archive.sqlite3")
            first = ImportPipeline(repository=repository).import_document("grok", document)
            second = ImportPipeline(repository=repository).import_document("grok", document)
            self.assertEqual(first.conversations_imported, 1)
            self.assertEqual(second.conversations_imported, 0)
            self.assertEqual(second.conversations_duplicate, 1)
            self.assertEqual(repository.count_conversations(), 1)
            repository.close()

    def test_schema_contains_stage_one_persistence_boundaries(self):
        repository = SQLiteRepository(":memory:")
        tables = {
            row[0]
            for row in repository.connection.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table'"
            )
        }
        self.assertTrue({"accounts", "conversations", "messages", "content_parts", "provenance", "import_runs"} <= tables)
        self.assertEqual(repository.connection.execute("SELECT version FROM schema_version ORDER BY version DESC").fetchone()[0], 3)
        self.assertTrue(repository.connection.execute(
            "SELECT 1 FROM sqlite_master WHERE name = 'search_index'"
        ).fetchone())
        repository.close()


if __name__ == "__main__":
    unittest.main()
