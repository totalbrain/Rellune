import json
import tempfile
import unittest
from pathlib import Path

from rellune_importer import ImportPipeline, OrganizationService, SQLiteRepository, SearchService, export_json


class Stage7ServiceTests(unittest.TestCase):
    def test_organization_filters_search_and_export_is_deterministic(self):
        document = {"conversations": [{
            "conversation_id": "org-1", "name": "Project planning",
            "messages": [{"message_id": "m-1", "role": "user", "text": "private launch notes"}],
        }]}
        with tempfile.TemporaryDirectory() as directory:
            repository = SQLiteRepository(Path(directory) / "archive.sqlite3")
            ImportPipeline(repository=repository).import_document("grok", document)
            conversation_id = repository.load_archive().conversations[0].local_id
            organization = OrganizationService(repository)
            project_id = organization.create_project("Launch")
            tag_id = organization.create_tag("private")
            organization.organize(conversation_id, project_ids=[project_id], tag_ids=[tag_id])
            service = SearchService(repository)
            self.assertEqual(len(service.search("notes", project="Launch", tag="private")), 1)
            first = export_json(repository)
            second = export_json(repository)
            self.assertEqual(first, second)
            payload = json.loads(first)
            self.assertEqual(payload["archive_format_version"], "1.0")
            self.assertEqual(len(payload["conversations"]), 1)
            repository.close()

    def test_delete_removes_canonical_and_projection_and_backup_reopens(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            repository = SQLiteRepository(root / "archive.sqlite3")
            ImportPipeline(repository=repository).import_document("grok", {"conversations": [{
                "conversation_id": "delete-1", "messages": [{"role": "user", "text": "erase me"}],
            }]})
            conversation_id = repository.load_archive().conversations[0].local_id
            report = repository.delete_data(conversation_id=conversation_id)
            self.assertEqual(report["conversations_deleted"], 1)
            self.assertEqual(repository.count_conversations(), 0)
            self.assertEqual(SearchService(repository).search("erase"), [])
            backup = root / "backup.sqlite3"
            repository.backup(backup)
            repository.close()
            restored = SQLiteRepository(backup)
            self.assertEqual(restored.count_conversations(), 0)
            restored.close()

    def test_backup_restore_and_retention_are_integrity_checked(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source_dir = root / "managed-sources"
            repository = SQLiteRepository(root / "archive.sqlite3", retention_dir=source_dir, max_source_size=32)
            retained = repository.retain_source(b"sanitized raw export")
            retained_path = source_dir / retained["integrity_hash"]
            self.assertTrue(retained_path.exists())
            self.assertEqual(repository.retained_sources()[0]["retention_state"], "retained")
            self.assertTrue(repository.purge_source(retained["source_ref"]))
            self.assertFalse(retained_path.exists())
            with self.assertRaises(ValueError):
                repository.retain_source(b"x" * 33)
            ImportPipeline(repository=repository).import_document("grok", {"conversations": [{
                "conversation_id": "backup-1", "messages": [{"role": "user", "text": "backup payload"}],
            }]})
            backup = root / "archive.backup.sqlite3"
            repository.backup(backup)
            restored_path = root / "restored.sqlite3"
            SQLiteRepository.restore(backup, restored_path)
            restored = SQLiteRepository(restored_path, retention_dir=root / "restored-sources")
            self.assertEqual(restored.connection.execute("SELECT MAX(version) FROM schema_version").fetchone()[0], 3)
            self.assertEqual(restored.count_conversations(), 1)
            restored.close()
            repository.close()

    def test_large_archive_import_and_archive_level_rollback(self):
        with tempfile.TemporaryDirectory() as directory:
            repository = SQLiteRepository(Path(directory) / "archive.sqlite3")
            conversations = [
                {"conversation_id": f"large-{index}", "name": f"Conversation {index}", "messages": [
                    {"message_id": f"message-{index}-{turn}", "role": "user", "text": f"sanitized payload {index} {turn}"}
                    for turn in range(5)
                ]}
                for index in range(200)
            ]
            summary = ImportPipeline(repository=repository).import_document("grok", {"conversations": conversations})
            self.assertEqual(summary.conversations_imported, 200)
            self.assertEqual(repository.count_conversations(), 200)
            self.assertEqual(repository.rebuild_search_index(), 1000)
            failed = ImportPipeline(repository=repository).import_document("grok", {
                "conversations": [{"conversation_id": "will-rollback", "messages": "not-an-array"}]
            })
            self.assertEqual(failed.status, "failed")
            self.assertEqual(repository.count_conversations(), 200)
            self.assertEqual(repository.connection.execute("SELECT COUNT(*) FROM import_runs WHERE status = 'failed'").fetchone()[0], 1)
            repository.close()


if __name__ == "__main__":
    unittest.main()
