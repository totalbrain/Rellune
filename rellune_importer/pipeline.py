from __future__ import annotations

import hashlib
import json
from contextlib import contextmanager
from typing import Any, Iterable
from uuid import uuid4

from .adapters import Adapter, ChatGPTAdapter, GrokAdapter, ReferenceFixtureAdapter
from .models import Archive, ImportSummary
from .persistence import SQLiteRepository


class ImportPipeline:
    """Incremental, provider-isolated import pipeline."""

    def __init__(self, adapters: Iterable[Adapter] | None = None, archive: Archive | None = None, repository: SQLiteRepository | None = None, *, include_reference: bool = False):
        default_adapters: tuple[Adapter, ...] = (ChatGPTAdapter(), GrokAdapter())
        if include_reference:
            default_adapters = (ReferenceFixtureAdapter(),) + default_adapters
        self.adapters = {
            adapter.provider: adapter
            for adapter in (adapters or default_adapters)
        }
        self.repository = repository
        self.archive = archive or (repository.load_archive() if repository else Archive())

    def import_document(self, provider: str, document: Any, *, input_name: str = "input.json") -> ImportSummary:
        adapter = self.adapters.get(provider)
        if adapter is None:
            raise ValueError(f"unsupported provider: {provider}")
        fingerprint = hashlib.sha256(json.dumps(document, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()
        run_id = str(uuid4())
        summary = ImportSummary(run_id, provider, fingerprint, adapter.version, "completed")
        imported_conversations = []
        imported_provenance = []
        try:
            transaction = self.repository.transaction() if self.repository else _null_transaction()
            with transaction:
                if self.repository:
                    self.repository.prepare_import_run(summary)
                for index, parsed in enumerate(adapter.parse(document, run_id=run_id, fingerprint=fingerprint)):
                    conversation, provenance = parsed
                    summary.conversations_seen += 1
                    summary.warnings.extend(provenance.mapping_warnings)
                    duplicate = self._duplicate(conversation, fingerprint)
                    if duplicate:
                        summary.conversations_duplicate += 1
                        summary.warnings.append(f"duplicate conversation skipped: {conversation.source_id or conversation.local_id}")
                        continue
                    if not conversation.title and not conversation.messages:
                        summary.failures.append(f"conversations[{index}]: empty conversation")
                        continue
                    if self.repository:
                        self.repository.save_conversation(conversation, provenance)
                        imported_conversations.append(conversation)
                        imported_provenance.append(provenance)
                    else:
                        self.archive.conversations.append(conversation)
                        self.archive.provenance.append(provenance)
                    summary.conversations_imported += 1
                    summary.messages_imported += len(conversation.messages)
        except (ValueError, TypeError, json.JSONDecodeError) as error:
            summary.status = "failed"
            summary.failures.append(f"archive-level error: {error}")
        else:
            self.archive.conversations.extend(imported_conversations)
            self.archive.provenance.extend(imported_provenance)
        if self.repository:
            self.repository.save_import_summary(summary)
        return summary

    def _duplicate(self, conversation, fingerprint: str) -> bool:
        if self.repository:
            return self.repository.find_duplicate(conversation, fingerprint)
        for existing in self.archive.conversations:
            if existing.provider != conversation.provider or existing.account_id != conversation.account_id:
                continue
            if conversation.source_id and existing.source_id == conversation.source_id:
                return True
            if not conversation.source_id and existing.provenance_id:
                for provenance in self.archive.provenance:
                    if provenance.source_archive_fingerprint == fingerprint and provenance.source_record == conversation.provenance_id:
                        return True
        return False

    def validate(self) -> list[str]:
        errors: list[str] = []
        seen_ids: set[str] = set()
        for conversation in self.archive.conversations:
            if conversation.local_id in seen_ids:
                errors.append(f"duplicate local conversation id: {conversation.local_id}")
            seen_ids.add(conversation.local_id)
            if not conversation.account_id or not conversation.provider:
                errors.append(f"conversation {conversation.local_id} missing account/provider")
            orders = [message.order for message in conversation.messages]
            if orders != sorted(orders) or len(orders) != len(set(orders)):
                errors.append(f"conversation {conversation.local_id} has invalid message ordering")
            for message in conversation.messages:
                if message.conversation_id != conversation.local_id:
                    errors.append(f"message {message.local_id} points to another conversation")
                if not message.content:
                    errors.append(f"message {message.local_id} has no content parts")
        return errors


@contextmanager
def _null_transaction():
    yield

