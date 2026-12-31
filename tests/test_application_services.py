import tempfile
import unittest
from pathlib import Path

from rellune_importer.application import ApplicationServices
from rellune_importer.persistence import SQLiteRepository


class ApplicationServicesTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name)
        self.repository = SQLiteRepository(self.root / "archive.sqlite3")
        self.services = ApplicationServices(self.repository)

    def tearDown(self):
        self.repository.close()
        self.tempdir.cleanup()

    def test_import_search_browse_organize_export_and_validate(self):
        summary = self.services.import_document("grok", {
            "conversations": [{
                "conversation_id": "app-service-1",
                "name": "Application service integration",
                "messages": [
                    {"message_id": "app-message-1", "role": "user", "text": "service boundary test"},
                    {"message_id": "app-message-2", "role": "assistant", "text": "application facade ready"},
                ],
            }]
        })
        self.assertEqual(summary.status, "completed")
        self.assertEqual(summary.conversations_imported, 1)

        conversation = self.repository.load_archive().conversations[0]
        hits = self.services.search("boundary")
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0].conversation_id, conversation.local_id)
        self.assertEqual(self.services.browse(conversation.local_id).local_id, conversation.local_id)

        project_id = self.services.create_project("Facade")
        tag_id = self.services.create_tag("application")
        self.services.organize(conversation.local_id, project_ids=[project_id], tag_ids=[tag_id])
        self.assertEqual(len(self.services.search("boundary", project="Facade", tag="application")), 1)

        exported = self.services.export_archive()
        self.assertEqual(len(exported["conversations"]), 1)
        self.assertIn('"archive_format_version": "1.0"', self.services.export_json())
        self.assertEqual(self.services.validate(), [])

    def test_verified_backup_restore_delete_and_retention_are_application_operations(self):
        summary = self.services.import_document("grok", {
            "conversations": [{
                "conversation_id": "app-service-delete",
                "messages": [{"role": "user", "text": "delete through facade"}],
            }]
        })
        self.assertEqual(summary.status, "completed")
        conversation_id = self.repository.load_archive().conversations[0].local_id

        backup_path = self.root / "backup.sqlite3"
        backup_report = self.services.create_backup(backup_path)
        self.assertTrue(backup_report.valid)
        self.assertEqual(self.services.verify_backup(backup_path).sha256, backup_report.sha256)

        restored_path = self.root / "restored.sqlite3"
        restore_report = ApplicationServices.restore_backup(backup_path, restored_path)
        self.assertTrue(restore_report.valid)
        restored = SQLiteRepository(restored_path)
        self.assertEqual(restored.count_conversations(), 1)
        restored.close()

        with self.assertRaises(FileExistsError):
            self.services.create_backup(backup_path)
        with self.assertRaises(FileExistsError):
            ApplicationServices.restore_backup(backup_path, restored_path)

        retained = self.services.retain_source(b"synthetic sanitized fixture")
        self.assertTrue(self.services.purge_source(retained["source_ref"]))
        deleted = self.services.delete(conversation_id=conversation_id)
        self.assertEqual(deleted["conversations_deleted"], 1)
        self.assertIsNone(self.services.browse(conversation_id))

    def test_invalid_provider_is_reported_without_persistence(self):
        with self.assertRaises(ValueError):
            self.services.import_document("unknown-provider", {})
        self.assertEqual(self.repository.count_conversations(), 0)


if __name__ == "__main__":
    unittest.main()
