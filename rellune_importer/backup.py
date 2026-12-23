from __future__ import annotations

import hashlib
import os
import sqlite3
import tempfile
import shutil
from dataclasses import dataclass
from pathlib import Path

from .persistence import SQLiteRepository


@dataclass(frozen=True)
class BackupVerification:
    path: str
    valid: bool
    size_bytes: int
    sha256: str | None
    integrity_check: str
    foreign_key_errors: int
    schema_version: int | None
    errors: tuple[str, ...]


class ArchiveBackupService:
    """Create, verify, and restore SQLite backups without overwriting files."""

    @staticmethod
    def verify(path: str | Path) -> BackupVerification:
        target = Path(path)
        if target.is_symlink():
            raise ValueError("backup path must not be a symlink")
        if not target.is_file():
            raise FileNotFoundError(target)

        digest = hashlib.sha256()
        size = 0
        with target.open("rb") as handle:
            for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                digest.update(chunk)
                size += len(chunk)

        errors: list[str] = []
        integrity = "not-checked"
        foreign_key_errors = 0
        schema_version = None
        connection = None
        try:
            connection = sqlite3.connect(f"{target.resolve().as_uri()}?mode=ro", uri=True)
            rows = connection.execute("PRAGMA integrity_check").fetchall()
            integrity = "; ".join(str(row[0]) for row in rows)
            if not rows or any(row[0] != "ok" for row in rows):
                errors.append(f"SQLite integrity_check failed: {integrity}")

            foreign_keys = connection.execute("PRAGMA foreign_key_check").fetchall()
            foreign_key_errors = len(foreign_keys)
            if foreign_key_errors:
                errors.append(f"SQLite foreign_key_check found {foreign_key_errors} violation(s)")

            table = connection.execute(
                "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'schema_version'"
            ).fetchone()
            if table is None:
                errors.append("Rellune schema_version table is missing")
            else:
                row = connection.execute("SELECT MAX(version) FROM schema_version").fetchone()
                schema_version = row[0] if row else None
                if not isinstance(schema_version, int) or schema_version < 1:
                    errors.append("Rellune schema version is missing or invalid")
        except sqlite3.DatabaseError as error:
            integrity = "database-error"
            errors.append(f"SQLite verification failed: {error}")
        finally:
            if connection is not None:
                connection.close()

        return BackupVerification(
            path=str(target.resolve()),
            valid=not errors,
            size_bytes=size,
            sha256=digest.hexdigest(),
            integrity_check=integrity,
            foreign_key_errors=foreign_key_errors,
            schema_version=schema_version,
            errors=tuple(errors),
        )

    @staticmethod
    def _temporary_directory(parent: Path, prefix: str) -> Path:
        # Keep the temporary archive inside a private directory while SQLite writes it.
        return Path(tempfile.mkdtemp(prefix=prefix, dir=parent))

    @staticmethod
    def _publish_without_overwrite(temporary: Path, destination: Path) -> None:
        if destination.exists() or destination.is_symlink():
            raise FileExistsError(destination)
        # Restrict permissions before making the archive visible at its final path.
        try:
            os.chmod(temporary, 0o600)
        except OSError:
            # Windows ACLs, rather than POSIX mode bits, govern access there.
            pass
        # A hard link is an atomic, no-clobber publication on the same filesystem.
        os.link(temporary, destination)

    @classmethod
    def create_backup(cls, repository: SQLiteRepository, destination: str | Path) -> BackupVerification:
        target = Path(destination).expanduser().absolute()
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists() or target.is_symlink():
            raise FileExistsError(target)

        temporary_dir = cls._temporary_directory(target.parent, ".rellune-backup-")
        temporary = temporary_dir / "archive.sqlite3"
        try:
            repository.backup(temporary)
            report = cls.verify(temporary)
            if not report.valid:
                raise RuntimeError("Backup verification failed: " + "; ".join(report.errors))
            cls._publish_without_overwrite(temporary, target)
            return cls.verify(target)
        finally:
            shutil.rmtree(temporary_dir, ignore_errors=True)

    @classmethod
    def restore(cls, source: str | Path, destination: str | Path) -> BackupVerification:
        source_path = Path(source).expanduser().absolute()
        source_report = cls.verify(source_path)
        if not source_report.valid:
            raise ValueError("Source backup is invalid: " + "; ".join(source_report.errors))

        target = Path(destination).expanduser().absolute()
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists() or target.is_symlink():
            raise FileExistsError(target)

        temporary_dir = cls._temporary_directory(target.parent, ".rellune-restore-")
        temporary = temporary_dir / "archive.sqlite3"
        source_connection = None
        destination_connection = None
        try:
            source_connection = sqlite3.connect(
                f"{source_path.resolve().as_uri()}?mode=ro", uri=True
            )
            destination_connection = sqlite3.connect(str(temporary))
            source_connection.backup(destination_connection)
            destination_connection.commit()
            destination_connection.close()
            destination_connection = None
            source_connection.close()
            source_connection = None

            report = cls.verify(temporary)
            if not report.valid:
                raise RuntimeError("Restored database verification failed: " + "; ".join(report.errors))
            cls._publish_without_overwrite(temporary, target)
            return cls.verify(target)
        finally:
            if destination_connection is not None:
                destination_connection.close()
            if source_connection is not None:
                source_connection.close()
            if temporary.exists():
                temporary.unlink()
