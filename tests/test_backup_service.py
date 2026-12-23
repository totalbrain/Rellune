import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from rellune_importer.backup import ArchiveBackupService
from rellune_importer.persistence import SQLiteRepository
from rellune_importer.cli import main


class ArchiveBackupServiceTests(unittest.TestCase):
    def test_backup_verification_and_restore_to_new_location(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            repository = SQLiteRepository(root / "archive.sqlite3")
            backup_path = root / "backups" / "archive.backup.sqlite3"

            backup = ArchiveBackupService.create_backup(repository, backup_path)
            self.assertTrue(backup.valid)
            self.assertEqual(backup.integrity_check, "ok")
            self.assertGreater(backup.size_bytes, 0)
            self.assertEqual(len(backup.sha256 or ""), 64)
            self.assertIsNotNone(backup.schema_version)

            restored_path = root / "recovery" / "restored.sqlite3"
            restored = ArchiveBackupService.restore(backup_path, restored_path)
            self.assertTrue(restored.valid)
            reopened = SQLiteRepository(restored_path)
            self.assertEqual(reopened.count_conversations(), 0)
            reopened.close()
            repository.close()

    def test_backup_and_restore_never_overwrite_existing_files(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            repository = SQLiteRepository(root / "archive.sqlite3")
            backup_path = root / "backup.sqlite3"
            backup_path.write_bytes(b"keep this file")
            with self.assertRaises(FileExistsError):
                ArchiveBackupService.create_backup(repository, backup_path)
            self.assertEqual(backup_path.read_bytes(), b"keep this file")

            valid_backup = root / "valid.sqlite3"
            ArchiveBackupService.create_backup(repository, valid_backup)
            with self.assertRaises(FileExistsError):
                ArchiveBackupService.restore(valid_backup, backup_path)
            self.assertEqual(backup_path.read_bytes(), b"keep this file")
            repository.close()

    def test_verify_rejects_corrupt_and_non_rellune_files(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            corrupt = root / "corrupt.sqlite3"
            corrupt.write_bytes(b"not a sqlite database")
            report = ArchiveBackupService.verify(corrupt)
            self.assertFalse(report.valid)
            self.assertTrue(report.errors)

            unrelated = root / "unrelated.sqlite3"
            import sqlite3
            connection = sqlite3.connect(unrelated)
            connection.execute("CREATE TABLE unrelated (id INTEGER PRIMARY KEY)")
            connection.commit()
            connection.close()
            report = ArchiveBackupService.verify(unrelated)
            self.assertFalse(report.valid)
            self.assertIn("schema_version", " ".join(report.errors))

    def test_cli_verify_backup_reports_validity_without_opening_default_archive(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            repository = SQLiteRepository(root / "archive.sqlite3")
            backup_path = root / "backup.sqlite3"
            ArchiveBackupService.create_backup(repository, backup_path)
            repository.close()

            output = StringIO()
            with redirect_stdout(output):
                self.assertEqual(main(["verify-backup", str(backup_path)]), 0)
            report = json.loads(output.getvalue())
            self.assertTrue(report["valid"])
            self.assertEqual(report["integrity_check"], "ok")

    def test_restore_rejects_invalid_source_before_creating_destination(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            invalid = root / "invalid.sqlite3"
            invalid.write_text("invalid", encoding="utf-8")
            destination = root / "restored.sqlite3"
            with self.assertRaises(ValueError):
                ArchiveBackupService.restore(invalid, destination)
            self.assertFalse(destination.exists())


if __name__ == "__main__":
    unittest.main()
