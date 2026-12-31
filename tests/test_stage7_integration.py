import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from rellune_importer.cli import main
from rellune_importer.persistence import SQLiteRepository


class Stage7IntegrationTests(unittest.TestCase):
    def test_cli_backup_restore_and_verify_use_verified_services(self):
        fixture = Path(__file__).parent / "fixtures" / "virtual_export_fixture"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            database = root / "archive.sqlite3"
            backup = root / "archive.backup.sqlite3"
            restored = root / "restored.sqlite3"

            with redirect_stdout(StringIO()):
                self.assertEqual(main(["--database", str(database), "import", "virtual", str(fixture)]), 0)
                backup_output = StringIO()
                with redirect_stdout(backup_output):
                    self.assertEqual(main(["--database", str(database), "backup", str(backup)]), 0)
            self.assertTrue(json.loads(backup_output.getvalue())["valid"])

            verify_output = StringIO()
            with redirect_stdout(verify_output):
                self.assertEqual(main(["verify-backup", str(backup)]), 0)
            self.assertTrue(json.loads(verify_output.getvalue())["valid"])

            restore_output = StringIO()
            with redirect_stdout(restore_output):
                self.assertEqual(main(["restore", str(backup), str(restored)]), 0)
            self.assertTrue(json.loads(restore_output.getvalue())["valid"])

    def test_cli_imports_provider_neutral_directory_fixture(self):
        fixture = Path(__file__).parent / "fixtures" / "virtual_export_fixture"
        with tempfile.TemporaryDirectory() as directory:
            database = Path(directory) / "virtual.sqlite3"
            output = StringIO()
            with redirect_stdout(output):
                self.assertEqual(main(["--database", str(database), "import", "virtual", str(fixture)]), 0)

            summary = json.loads(output.getvalue())
            self.assertEqual(summary["provider"], "virtual")
            self.assertEqual(summary["conversations_imported"], 2)
            self.assertTrue(summary["warnings"])

            repository = SQLiteRepository(database)
            archive = repository.load_archive()
            self.assertEqual({conversation.provider for conversation in archive.conversations}, {"virtual"})
            self.assertIn("export_datasets", archive.conversations[0].extensions)
            self.assertEqual(
                archive.conversations[0].extensions["export_datasets"]["library_files"][0]["file_id"],
                "virtual-file-001",
            )
            inventory = archive.conversations[0].extensions["export_datasets"]["file_inventory"]
            inventory_paths = {entry["path"] for entry in inventory}
            self.assertIn("index.html", inventory_paths)
            self.assertIn("assets/virtual-file-001.dat", inventory_paths)
            self.assertTrue(all(len(entry["sha256"]) == 64 for entry in inventory))
            repository.close()

    def test_cli_imports_both_synthetic_providers_and_rebuilds_search(self):
        chatgpt = [{
            "id": "chat-stage7",
            "title": "Synthetic launch",
            "mapping": {
                "root": {"message": None},
                "u": {"parent": "root", "message": {
                    "id": "m-u", "author": {"role": "user"},
                    "content": {"parts": ["prepare the release checklist"]},
                }},
            },
        }]
        grok = {"conversations": [{
            "conversation_id": "grok-stage7",
            "name": "Synthetic migration",
            "messages": [{"message_id": "m-g", "role": "assistant", "text": "migration is ready"}],
        }]}
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            chatgpt_path = root / "chatgpt.json"
            grok_path = root / "grok.json"
            database = root / "archive.sqlite3"
            chatgpt_path.write_text(json.dumps(chatgpt), encoding="utf-8")
            grok_path.write_text(json.dumps(grok), encoding="utf-8")

            for provider, path in (("chatgpt", chatgpt_path), ("grok", grok_path)):
                output = StringIO()
                with redirect_stdout(output):
                    self.assertEqual(main(["--database", str(database), "import", provider, str(path)]), 0)
                self.assertEqual(json.loads(output.getvalue())["conversations_imported"], 1)

            output = StringIO()
            with redirect_stdout(output):
                self.assertEqual(main(["--database", str(database), "search", "migration"]), 0)
            hits = json.loads(output.getvalue())
            self.assertEqual(len(hits), 1)
            self.assertEqual(hits[0]["provider"], "grok")

            output = StringIO()
            with redirect_stdout(output):
                self.assertEqual(main(["--database", str(database), "rebuild"]), 0)
            self.assertEqual(json.loads(output.getvalue())["indexed_messages"], 2)

            repository = SQLiteRepository(database)
            self.assertEqual(repository.count_conversations(), 2)
            repository.close()

    def test_cli_imports_chatgpt_export_directory_with_optional_datasets(self):
        conversations = [{
            "conversation_id": "chat-directory",
            "title": "Directory export",
            "mapping": {
                "root": {"message": None},
                "u": {"parent": "client-created-root", "message": {
                    "id": "m-u", "author": {"role": "user"},
                    "content": {"content_type": "text", "parts": ["hello"]},
                }},
            },
        }]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "export"
            root.mkdir()
            (root / "conversations.json").write_text(json.dumps(conversations), encoding="utf-8")
            (root / "library_files.json").write_text(json.dumps([{"file_id": "file-1", "file_name": "x.png"}]), encoding="utf-8")
            database = Path(directory) / "archive.sqlite3"

            output = StringIO()
            with redirect_stdout(output):
                self.assertEqual(main(["--database", str(database), "import", "chatgpt", str(root)]), 0)
            summary = json.loads(output.getvalue())
            self.assertEqual(summary["conversations_imported"], 1)

            repository = SQLiteRepository(database)
            conversation = repository.load_archive().conversations[0]
            self.assertEqual(conversation.extensions["export_datasets"]["library_files"][0]["file_id"], "file-1")
            repository.close()


if __name__ == "__main__":
    unittest.main()
