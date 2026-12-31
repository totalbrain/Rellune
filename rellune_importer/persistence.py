from __future__ import annotations

import json
import hashlib
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

from .models import Archive, ContentPart, Conversation, Message, Provenance


SCHEMA_VERSION = 3


def _json(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, default=str)


def _loads(value: str | None, default):
    if value is None:
        return default
    return json.loads(value)


class SQLiteRepository:
    """Authoritative SQLite persistence for the local MVP archive."""

    def __init__(self, path: str | Path, *, retention_dir: str | Path | None = None, max_source_size: int = 50 * 1024 * 1024):
        self.path = str(path)
        self.retention_dir = Path(retention_dir) if retention_dir else (Path(self.path).parent / "sources" if self.path != ":memory:" else Path.cwd() / ".rellune-sources")
        self.max_source_size = max_source_size
        self.connection = sqlite3.connect(self.path)
        self.connection.row_factory = sqlite3.Row
        self.connection.execute("PRAGMA foreign_keys = ON")
        self.connection.execute("PRAGMA busy_timeout = 5000")
        if self.path != ":memory:":
            self.connection.execute("PRAGMA journal_mode = WAL")
        self.migrate()

    def close(self) -> None:
        self.connection.close()

    def migrate(self) -> None:
        self.connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS schema_version (
                version INTEGER PRIMARY KEY,
                applied_at TEXT NOT NULL DEFAULT (datetime('now'))
            );
            CREATE TABLE IF NOT EXISTS accounts (
                local_id TEXT PRIMARY KEY,
                display_name TEXT,
                lifecycle TEXT NOT NULL DEFAULT 'active'
            );
            CREATE TABLE IF NOT EXISTS providers (
                provider_key TEXT PRIMARY KEY,
                display_name TEXT NOT NULL,
                adapter_version TEXT
            );
            CREATE TABLE IF NOT EXISTS import_runs (
                import_run_id TEXT PRIMARY KEY,
                account_id TEXT NOT NULL REFERENCES accounts(local_id),
                provider_key TEXT NOT NULL REFERENCES providers(provider_key),
                input_fingerprint TEXT NOT NULL,
                adapter_version TEXT NOT NULL,
                status TEXT NOT NULL,
                conversations_seen INTEGER NOT NULL DEFAULT 0,
                conversations_imported INTEGER NOT NULL DEFAULT 0,
                conversations_duplicate INTEGER NOT NULL DEFAULT 0,
                messages_imported INTEGER NOT NULL DEFAULT 0,
                warnings_json TEXT NOT NULL DEFAULT '[]',
                failures_json TEXT NOT NULL DEFAULT '[]'
            );
            CREATE TABLE IF NOT EXISTS provenance (
                provenance_id TEXT PRIMARY KEY,
                provider_key TEXT NOT NULL REFERENCES providers(provider_key),
                import_run_id TEXT NOT NULL REFERENCES import_runs(import_run_id),
                source_archive_fingerprint TEXT NOT NULL,
                source_record TEXT NOT NULL,
                mapping_warnings_json TEXT NOT NULL DEFAULT '[]',
                retention_state TEXT NOT NULL DEFAULT 'not-retained',
                captured_at TEXT,
                UNIQUE(import_run_id, source_record)
            );
            CREATE TABLE IF NOT EXISTS conversations (
                local_id TEXT PRIMARY KEY,
                account_id TEXT NOT NULL REFERENCES accounts(local_id),
                provider_key TEXT NOT NULL REFERENCES providers(provider_key),
                title TEXT,
                source_id TEXT,
                created_at TEXT,
                updated_at TEXT,
                extensions_json TEXT NOT NULL DEFAULT '{}',
                provenance_id TEXT REFERENCES provenance(provenance_id),
                lifecycle TEXT NOT NULL DEFAULT 'active',
                UNIQUE(account_id, provider_key, source_id)
            );
            CREATE TABLE IF NOT EXISTS messages (
                local_id TEXT PRIMARY KEY,
                conversation_id TEXT NOT NULL REFERENCES conversations(local_id) ON DELETE CASCADE,
                role TEXT NOT NULL,
                message_order INTEGER NOT NULL,
                source_id TEXT,
                created_at TEXT,
                updated_at TEXT,
                parent_message_id TEXT,
                source_role TEXT,
                extensions_json TEXT NOT NULL DEFAULT '{}',
                provenance_id TEXT REFERENCES provenance(provenance_id),
                UNIQUE(conversation_id, message_order)
            );
            CREATE TABLE IF NOT EXISTS content_parts (
                message_id TEXT NOT NULL REFERENCES messages(local_id) ON DELETE CASCADE,
                part_order INTEGER NOT NULL,
                kind TEXT NOT NULL,
                value_json TEXT NOT NULL,
                source_metadata_json TEXT NOT NULL DEFAULT '{}',
                preservation_json TEXT NOT NULL DEFAULT '{}',
                PRIMARY KEY(message_id, part_order)
            );
            CREATE TABLE IF NOT EXISTS branches (
                local_id TEXT PRIMARY KEY,
                conversation_id TEXT NOT NULL REFERENCES conversations(local_id) ON DELETE CASCADE,
                branch_key TEXT NOT NULL,
                parent_message_id TEXT,
                source_id TEXT,
                provenance_id TEXT REFERENCES provenance(provenance_id)
            );
            CREATE TABLE IF NOT EXISTS artifacts (
                local_id TEXT PRIMARY KEY,
                conversation_id TEXT REFERENCES conversations(local_id) ON DELETE CASCADE,
                owner_message_id TEXT REFERENCES messages(local_id) ON DELETE CASCADE,
                kind TEXT NOT NULL,
                source_id TEXT,
                source_reference TEXT,
                media_type TEXT,
                size_bytes INTEGER,
                integrity_hash TEXT,
                retention_state TEXT NOT NULL DEFAULT 'not-retained',
                extensions_json TEXT NOT NULL DEFAULT '{}'
            );
            CREATE TABLE IF NOT EXISTS projects (
                local_id TEXT PRIMARY KEY,
                account_id TEXT NOT NULL REFERENCES accounts(local_id),
                name TEXT NOT NULL,
                lifecycle TEXT NOT NULL DEFAULT 'active'
            );
            CREATE TABLE IF NOT EXISTS tags (
                local_id TEXT PRIMARY KEY,
                account_id TEXT NOT NULL REFERENCES accounts(local_id),
                name TEXT NOT NULL,
                lifecycle TEXT NOT NULL DEFAULT 'active'
            );
            CREATE TABLE IF NOT EXISTS conversation_projects (
                conversation_id TEXT NOT NULL REFERENCES conversations(local_id) ON DELETE CASCADE,
                project_id TEXT NOT NULL REFERENCES projects(local_id) ON DELETE CASCADE,
                PRIMARY KEY(conversation_id, project_id)
            );
            CREATE TABLE IF NOT EXISTS conversation_tags (
                conversation_id TEXT NOT NULL REFERENCES conversations(local_id) ON DELETE CASCADE,
                tag_id TEXT NOT NULL REFERENCES tags(local_id) ON DELETE CASCADE,
                PRIMARY KEY(conversation_id, tag_id)
            );
            CREATE TABLE IF NOT EXISTS tool_calls (
                local_id TEXT PRIMARY KEY,
                message_id TEXT NOT NULL REFERENCES messages(local_id) ON DELETE CASCADE,
                name TEXT,
                input_json TEXT,
                result_json TEXT,
                status TEXT,
                created_at TEXT,
                source_id TEXT,
                extensions_json TEXT NOT NULL DEFAULT '{}'
            );
            CREATE TABLE IF NOT EXISTS retained_sources (
                source_ref TEXT PRIMARY KEY,
                relative_path TEXT NOT NULL UNIQUE,
                size_bytes INTEGER NOT NULL,
                integrity_hash TEXT NOT NULL,
                retention_state TEXT NOT NULL DEFAULT 'retained',
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            );
            CREATE INDEX IF NOT EXISTS idx_conversations_account_lifecycle
                ON conversations(account_id, lifecycle);
            CREATE INDEX IF NOT EXISTS idx_messages_conversation_order
                ON messages(conversation_id, message_order);
            """
        )
        self.connection.executescript(
            """
            CREATE VIRTUAL TABLE IF NOT EXISTS search_index USING fts5(
                conversation_id UNINDEXED,
                message_id UNINDEXED,
                account_id UNINDEXED,
                provider,
                lifecycle UNINDEXED,
                title,
                body,
                role,
                labels
            );
            """
        )
        if self.connection.execute("SELECT 1 FROM schema_version WHERE version = ?", (SCHEMA_VERSION,)).fetchone() is None:
            self.connection.execute("INSERT INTO schema_version(version) VALUES (?)", (SCHEMA_VERSION,))
        self.connection.commit()

    @contextmanager
    def transaction(self) -> Iterator[None]:
        try:
            self.connection.execute("BEGIN")
            yield
        except Exception:
            self.connection.rollback()
            raise
        else:
            self.connection.commit()

    def _ensure_account_provider(self, account_id: str, provider: str, adapter_version: str = "0.1") -> None:
        self.connection.execute(
            "INSERT OR IGNORE INTO accounts(local_id, display_name) VALUES (?, ?)",
            (account_id, account_id),
        )
        self.connection.execute(
            "INSERT OR IGNORE INTO providers(provider_key, display_name, adapter_version) VALUES (?, ?, ?)",
            (provider, provider, adapter_version),
        )

    def save_import_summary(self, summary, account_id: str = "local-account") -> None:
        self._ensure_account_provider(account_id, summary.provider, summary.adapter_version)
        self.connection.execute(
            """INSERT INTO import_runs
            (import_run_id, account_id, provider_key, input_fingerprint, adapter_version,
             status, conversations_seen, conversations_imported, conversations_duplicate,
             messages_imported, warnings_json, failures_json)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(import_run_id) DO UPDATE SET
                status = excluded.status,
                conversations_seen = excluded.conversations_seen,
                conversations_imported = excluded.conversations_imported,
                conversations_duplicate = excluded.conversations_duplicate,
                messages_imported = excluded.messages_imported,
                warnings_json = excluded.warnings_json,
                failures_json = excluded.failures_json""",
            (summary.import_run_id, account_id, summary.provider, summary.input_fingerprint,
             summary.adapter_version, summary.status, summary.conversations_seen,
             summary.conversations_imported, summary.conversations_duplicate,
             summary.messages_imported, _json(summary.warnings), _json(summary.failures)),
        )
        self.connection.commit()

    def prepare_import_run(self, summary, account_id: str = "local-account") -> None:
        """Create the parent row before provenance/conversation rows in a transaction."""
        self._ensure_account_provider(account_id, summary.provider, summary.adapter_version)
        self.connection.execute(
            """INSERT INTO import_runs
            (import_run_id, account_id, provider_key, input_fingerprint, adapter_version, status)
            VALUES (?, ?, ?, ?, ?, ?)""",
            (summary.import_run_id, account_id, summary.provider, summary.input_fingerprint,
             summary.adapter_version, "running"),
        )

    def find_duplicate(self, conversation: Conversation, fingerprint: str) -> bool:
        if conversation.source_id is not None:
            row = self.connection.execute(
                "SELECT 1 FROM conversations WHERE account_id = ? AND provider_key = ? AND source_id = ? AND lifecycle = 'active'",
                (conversation.account_id, conversation.provider, conversation.source_id),
            ).fetchone()
            return row is not None
        row = self.connection.execute(
            """SELECT 1 FROM provenance p JOIN conversations c ON c.provenance_id = p.provenance_id
               WHERE c.account_id = ? AND c.provider_key = ? AND c.lifecycle = 'active'
                 AND p.source_archive_fingerprint = ? AND p.source_record = ?""",
            (conversation.account_id, conversation.provider, fingerprint, conversation.provenance_id),
        ).fetchone()
        return row is not None

    def save_conversation(self, conversation: Conversation, provenance: Provenance) -> None:
        self._ensure_account_provider(conversation.account_id, conversation.provider)
        provenance_id = f"{provenance.import_run_id}:{provenance.source_record}"
        self.connection.execute(
            """INSERT INTO provenance
            (provenance_id, provider_key, import_run_id, source_archive_fingerprint,
             source_record, mapping_warnings_json, retention_state, captured_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (provenance_id, provenance.provider, provenance.import_run_id,
             provenance.source_archive_fingerprint, provenance.source_record,
             _json(provenance.mapping_warnings), provenance.retention_state, provenance.captured_at),
        )
        self.connection.execute(
            """INSERT INTO conversations
            (local_id, account_id, provider_key, title, source_id, created_at, updated_at,
             extensions_json, provenance_id, lifecycle)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (conversation.local_id, conversation.account_id, conversation.provider,
             conversation.title, conversation.source_id, conversation.created_at,
             conversation.updated_at, _json(conversation.extensions), provenance_id,
             conversation.lifecycle),
        )
        for message in conversation.messages:
            self.connection.execute(
                """INSERT INTO messages
                (local_id, conversation_id, role, message_order, source_id, created_at,
                 updated_at, parent_message_id, source_role, extensions_json, provenance_id)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (message.local_id, conversation.local_id, message.role, message.order,
                 message.source_id, message.created_at, message.updated_at,
                 message.parent_message_id, message.source_role, _json(message.extensions),
                 provenance_id),
            )
            for part_order, part in enumerate(message.content):
                self.connection.execute(
                    """INSERT INTO content_parts
                    (message_id, part_order, kind, value_json, source_metadata_json, preservation_json)
                    VALUES (?, ?, ?, ?, ?, ?)""",
                    (message.local_id, part_order, part.kind, _json(part.value),
                     _json(part.source_metadata), _json(part.preservation)),
                )
            self._index_message(conversation, message)

    @staticmethod
    def _searchable_text(message: Message) -> str:
        values = []
        for part in message.content:
            if part.kind in {"text", "code", "link"}:
                values.append(str(part.value))
            elif part.preservation.get("searchable_text"):
                values.append(str(part.preservation["searchable_text"]))
        return " ".join(values)

    def _index_message(self, conversation: Conversation, message: Message) -> None:
        labels = self._conversation_labels(conversation.local_id)
        self.connection.execute(
            """INSERT INTO search_index
               (conversation_id, message_id, account_id, provider, lifecycle,
                title, body, role, labels)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (conversation.local_id, message.local_id, conversation.account_id,
             conversation.provider, conversation.lifecycle, conversation.title or "",
             self._searchable_text(message), message.role, labels),
        )

    def _conversation_labels(self, conversation_id: str) -> str:
        rows = self.connection.execute(
            """SELECT name FROM projects p JOIN conversation_projects cp ON cp.project_id = p.local_id
               WHERE cp.conversation_id = ? AND p.lifecycle = 'active'
               UNION ALL SELECT name FROM tags t JOIN conversation_tags ct ON ct.tag_id = t.local_id
               WHERE ct.conversation_id = ? AND t.lifecycle = 'active' ORDER BY name""",
            (conversation_id, conversation_id),
        ).fetchall()
        return " ".join(row[0] for row in rows)

    def create_organization(self, kind: str, name: str, account_id: str = "local-account") -> str:
        if kind not in {"project", "tag"} or not name.strip():
            raise ValueError("organization kind must be project or tag and name must not be empty")
        table = "projects" if kind == "project" else "tags"
        local_id = f"{kind}:{account_id}:{name.strip().casefold()}"
        self.connection.execute(
            "INSERT OR IGNORE INTO accounts(local_id, display_name) VALUES (?, ?)",
            (account_id, account_id),
        )
        self.connection.execute(
            f"INSERT OR IGNORE INTO {table}(local_id, account_id, name) VALUES (?, ?, ?)",
            (local_id, account_id, name.strip()),
        )
        self.connection.commit()
        return local_id

    def organize(self, conversation_id: str, *, project_ids=(), tag_ids=(), account_id: str = "local-account") -> dict:
        with self.transaction():
            row = self.connection.execute(
                "SELECT 1 FROM conversations WHERE local_id = ? AND account_id = ? AND lifecycle = 'active'",
                (conversation_id, account_id),
            ).fetchone()
            if row is None:
                raise ValueError("conversation is not active in the selected account")
            for project_id in project_ids:
                if self.connection.execute("SELECT 1 FROM projects WHERE local_id = ? AND account_id = ? AND lifecycle = 'active'", (project_id, account_id)).fetchone() is None:
                    raise ValueError(f"unknown project: {project_id}")
                self.connection.execute("INSERT OR IGNORE INTO conversation_projects VALUES (?, ?)", (conversation_id, project_id))
            for tag_id in tag_ids:
                if self.connection.execute("SELECT 1 FROM tags WHERE local_id = ? AND account_id = ? AND lifecycle = 'active'", (tag_id, account_id)).fetchone() is None:
                    raise ValueError(f"unknown tag: {tag_id}")
                self.connection.execute("INSERT OR IGNORE INTO conversation_tags VALUES (?, ?)", (conversation_id, tag_id))
            self.connection.execute("DELETE FROM search_index WHERE conversation_id = ?", (conversation_id,))
            conversation = self.get_conversation(conversation_id)
            assert conversation is not None
            for message in conversation.messages:
                self._index_message(conversation, message)
        return {"conversation_id": conversation_id, "project_ids": list(project_ids), "tag_ids": list(tag_ids)}

    def delete_data(self, *, conversation_id: str | None = None, account_id: str = "local-account") -> dict:
        with self.transaction():
            if conversation_id is None:
                rows = self.connection.execute("SELECT local_id FROM conversations WHERE account_id = ?", (account_id,)).fetchall()
                ids = [row[0] for row in rows]
            else:
                ids = [conversation_id] if self.connection.execute("SELECT 1 FROM conversations WHERE local_id = ? AND account_id = ?", (conversation_id, account_id)).fetchone() else []
            for local_id in ids:
                self.connection.execute("DELETE FROM search_index WHERE conversation_id = ?", (local_id,))
                self.connection.execute("DELETE FROM conversations WHERE local_id = ?", (local_id,))
        return {"conversations_deleted": len(ids), "retained_sources": 0, "failures": []}

    def backup(self, destination: str | Path) -> None:
        destination = str(destination)
        escaped = destination.replace("'", "''")
        self.connection.execute(f"VACUUM INTO '{escaped}'")

    @staticmethod
    def restore(source: str | Path, destination: str | Path) -> None:
        """Restore a SQLite backup without copying WAL sidecars manually."""
        source_connection = sqlite3.connect(str(source))
        destination_connection = sqlite3.connect(str(destination))
        try:
            source_connection.backup(destination_connection)
            destination_connection.commit()
        finally:
            destination_connection.close()
            source_connection.close()

    def retain_source(self, content: bytes, *, source_ref: str | None = None) -> dict:
        """Store raw source below the managed directory using an opaque hash name."""
        if not isinstance(content, bytes):
            raise TypeError("retained source must be bytes")
        if len(content) > self.max_source_size:
            raise ValueError(f"retained source exceeds {self.max_source_size} bytes")
        digest = hashlib.sha256(content).hexdigest()
        opaque_ref = source_ref or f"sha256:{digest}"
        self.retention_dir.mkdir(parents=True, exist_ok=True)
        target = (self.retention_dir / digest).resolve()
        root = self.retention_dir.resolve()
        if root not in target.parents:
            raise ValueError("retention path escapes managed directory")
        if not target.exists():
            temporary = target.with_suffix(".tmp")
            temporary.write_bytes(content)
            temporary.replace(target)
        self.connection.execute(
            """INSERT OR REPLACE INTO retained_sources
               (source_ref, relative_path, size_bytes, integrity_hash, retention_state)
               VALUES (?, ?, ?, ?, 'retained')""",
            (opaque_ref, target.relative_to(root).as_posix(), len(content), digest),
        )
        self.connection.commit()
        return {"source_ref": opaque_ref, "size_bytes": len(content), "integrity_hash": digest}

    def purge_source(self, source_ref: str) -> bool:
        row = self.connection.execute("SELECT relative_path FROM retained_sources WHERE source_ref = ?", (source_ref,)).fetchone()
        if row is None:
            return False
        target = (self.retention_dir / row["relative_path"]).resolve()
        root = self.retention_dir.resolve()
        if root in target.parents and target.exists():
            target.unlink()
        self.connection.execute("DELETE FROM retained_sources WHERE source_ref = ?", (source_ref,))
        self.connection.commit()
        return True

    def retained_sources(self) -> list[dict]:
        return [dict(row) for row in self.connection.execute("SELECT * FROM retained_sources ORDER BY source_ref")]

    def rebuild_search_index(self) -> int:
        """Recreate the derived FTS projection from active canonical records."""
        with self.transaction():
            self.connection.execute("DELETE FROM search_index")
            count = 0
            for row in self.connection.execute(
                "SELECT local_id FROM conversations WHERE lifecycle = 'active' ORDER BY rowid"
            ).fetchall():
                conversation = self.get_conversation(row["local_id"])
                if conversation is None:
                    continue
                for message in conversation.messages:
                    self._index_message(conversation, message)
                    count += 1
            return count

    def count_conversations(self) -> int:
        return int(self.connection.execute("SELECT COUNT(*) FROM conversations").fetchone()[0])

    def get_conversation(self, local_id: str) -> Conversation | None:
        row = self.connection.execute("SELECT * FROM conversations WHERE local_id = ?", (local_id,)).fetchone()
        if row is None:
            return None
        messages: list[Message] = []
        message_rows = self.connection.execute(
            "SELECT * FROM messages WHERE conversation_id = ? ORDER BY message_order", (local_id,)
        ).fetchall()
        for message_row in message_rows:
            parts = [
                ContentPart(
                    kind=part["kind"], value=_loads(part["value_json"], None),
                    source_metadata=_loads(part["source_metadata_json"], {}),
                    preservation=_loads(part["preservation_json"], {}),
                )
                for part in self.connection.execute(
                    "SELECT * FROM content_parts WHERE message_id = ? ORDER BY part_order",
                    (message_row["local_id"],),
                ).fetchall()
            ]
            messages.append(Message(
                local_id=message_row["local_id"], conversation_id=message_row["conversation_id"],
                role=message_row["role"], order=message_row["message_order"], content=parts,
                source_id=message_row["source_id"], created_at=message_row["created_at"],
                updated_at=message_row["updated_at"], parent_message_id=message_row["parent_message_id"],
                source_role=message_row["source_role"], extensions=_loads(message_row["extensions_json"], {}),
                provenance_id=message_row["provenance_id"],
            ))
        return Conversation(
            local_id=row["local_id"], account_id=row["account_id"], provider=row["provider_key"],
            title=row["title"], source_id=row["source_id"], created_at=row["created_at"],
            updated_at=row["updated_at"], messages=messages,
            extensions=_loads(row["extensions_json"], {}), provenance_id=row["provenance_id"],
            lifecycle=row["lifecycle"],
        )

    def load_archive(self) -> Archive:
        archive = Archive()
        for row in self.connection.execute("SELECT local_id FROM conversations ORDER BY rowid"):
            conversation = self.get_conversation(row["local_id"])
            if conversation is not None:
                archive.conversations.append(conversation)
        for row in self.connection.execute("SELECT * FROM provenance ORDER BY rowid"):
            archive.provenance.append(Provenance(
                provider=row["provider_key"], import_run_id=row["import_run_id"],
                source_archive_fingerprint=row["source_archive_fingerprint"],
                source_record=row["source_record"],
                mapping_warnings=_loads(row["mapping_warnings_json"], []),
                retention_state=row["retention_state"], captured_at=row["captured_at"],
            ))
        return archive
