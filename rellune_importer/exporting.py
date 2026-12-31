from __future__ import annotations

import json
from dataclasses import asdict
from .persistence import SQLiteRepository


ARCHIVE_FORMAT_VERSION = "1.0"


def export_archive(repository: SQLiteRepository, *, account_id: str = "local-account", conversation_ids=None) -> dict:
    ids = set(conversation_ids or [])
    archive = repository.load_archive()
    conversations = [c for c in archive.conversations if c.account_id == account_id and c.lifecycle == "active" and (not ids or c.local_id in ids)]
    selected = {c.local_id for c in conversations}
    provenance = [p for p in archive.provenance if any(c.provenance_id and c.provenance_id.endswith(p.source_record) for c in conversations)]
    return {
        "archive_format_version": ARCHIVE_FORMAT_VERSION,
        "canonical_schema_version": "1.0",
        "account_id": account_id,
        "conversations": [asdict(c) for c in sorted(conversations, key=lambda x: x.local_id)],
        "provenance": [asdict(p) for p in sorted(provenance, key=lambda x: (x.import_run_id, x.source_record))],
        "loss_report": [],
        "relationships": {
            "projects": [dict(row) for row in repository.connection.execute("SELECT * FROM projects WHERE account_id = ? AND lifecycle = 'active' ORDER BY local_id", (account_id,))],
            "tags": [dict(row) for row in repository.connection.execute("SELECT * FROM tags WHERE account_id = ? AND lifecycle = 'active' ORDER BY local_id", (account_id,))],
            "conversation_projects": [dict(row) for row in repository.connection.execute("SELECT * FROM conversation_projects ORDER BY conversation_id, project_id") if row["conversation_id"] in selected],
            "conversation_tags": [dict(row) for row in repository.connection.execute("SELECT * FROM conversation_tags ORDER BY conversation_id, tag_id") if row["conversation_id"] in selected],
        },
    }


def export_json(repository: SQLiteRepository, **kwargs) -> str:
    return json.dumps(export_archive(repository, **kwargs), ensure_ascii=False, sort_keys=True, indent=2)
