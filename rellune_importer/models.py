from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal

Role = Literal["user", "assistant", "system", "tool", "unknown"]
ContentKind = Literal["text", "image", "file", "link", "code", "unknown"]


@dataclass
class ContentPart:
    kind: ContentKind
    value: Any
    source_metadata: dict[str, Any] = field(default_factory=dict)
    preservation: dict[str, Any] = field(default_factory=dict)


@dataclass
class Provenance:
    provider: str
    import_run_id: str
    source_archive_fingerprint: str
    source_record: str
    mapping_warnings: list[str] = field(default_factory=list)
    retention_state: str = "not-retained"
    captured_at: str | None = None


@dataclass
class Message:
    local_id: str
    conversation_id: str
    role: Role
    order: int
    content: list[ContentPart]
    source_id: str | None = None
    created_at: str | None = None
    updated_at: str | None = None
    parent_message_id: str | None = None
    source_role: str | None = None
    extensions: dict[str, Any] = field(default_factory=dict)
    provenance_id: str | None = None


@dataclass
class Conversation:
    local_id: str
    account_id: str
    provider: str
    title: str | None
    source_id: str | None
    created_at: str | None
    updated_at: str | None
    messages: list[Message] = field(default_factory=list)
    extensions: dict[str, Any] = field(default_factory=dict)
    provenance_id: str | None = None
    lifecycle: str = "active"


@dataclass
class Archive:
    conversations: list[Conversation] = field(default_factory=list)
    provenance: list[Provenance] = field(default_factory=list)
    extensions: list[dict[str, Any]] = field(default_factory=list)


@dataclass
class ImportSummary:
    import_run_id: str
    provider: str
    input_fingerprint: str
    adapter_version: str
    status: str
    conversations_seen: int = 0
    conversations_imported: int = 0
    conversations_duplicate: int = 0
    messages_imported: int = 0
    warnings: list[str] = field(default_factory=list)
    failures: list[str] = field(default_factory=list)

