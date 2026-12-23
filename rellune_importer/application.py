from __future__ import annotations

from pathlib import Path
from typing import Any

from .backup import ArchiveBackupService, BackupVerification
from .exporting import export_archive, export_json
from .organization import OrganizationService
from .persistence import SQLiteRepository
from .pipeline import ImportPipeline
from .search import SearchService


class ApplicationServices:
    """Stable in-process application boundary for CLI and future local UI clients.

    The facade coordinates domain services and persistence while keeping callers
    independent from provider adapters, SQL statements, and storage details.
    It does not own the repository lifecycle; the composition root must close it.
    """

    def __init__(self, repository: SQLiteRepository, *, include_reference: bool = False):
        self.repository = repository
        self._include_reference = include_reference
        self._search = SearchService(repository)
        self._organization = OrganizationService(repository)

    def import_document(self, provider: str, document: Any, *, input_name: str = "input.json"):
        return ImportPipeline(
            repository=self.repository,
            include_reference=self._include_reference or provider == "virtual",
        ).import_document(provider, document, input_name=input_name)

    def search(
        self,
        query: str,
        *,
        account_id: str = "local-account",
        provider: str | None = None,
        project: str | None = None,
        tag: str | None = None,
        limit: int = 20,
    ):
        return self._search.search(
            query,
            account_id=account_id,
            provider=provider,
            project=project,
            tag=tag,
            limit=limit,
        )

    def browse(self, conversation_id: str):
        return self._search.browse_conversation(conversation_id)

    def rebuild_search_index(self) -> int:
        return self._search.rebuild()

    def validate(self) -> list[str]:
        return ImportPipeline(repository=self.repository).validate()

    def create_project(self, name: str, *, account_id: str = "local-account") -> str:
        return self._organization.create_project(name, account_id=account_id)

    def create_tag(self, name: str, *, account_id: str = "local-account") -> str:
        return self._organization.create_tag(name, account_id=account_id)

    def organize(
        self,
        conversation_id: str,
        *,
        project_ids=(),
        tag_ids=(),
        account_id: str = "local-account",
    ) -> dict:
        return self._organization.organize(
            conversation_id,
            project_ids=project_ids,
            tag_ids=tag_ids,
            account_id=account_id,
        )

    def export_archive(self, *, account_id: str = "local-account", conversation_ids=None) -> dict:
        return export_archive(
            self.repository,
            account_id=account_id,
            conversation_ids=conversation_ids,
        )

    def export_json(self, *, account_id: str = "local-account", conversation_ids=None) -> str:
        return export_json(
            self.repository,
            account_id=account_id,
            conversation_ids=conversation_ids,
        )

    def delete(self, *, conversation_id: str | None = None, account_id: str = "local-account") -> dict:
        return self.repository.delete_data(
            conversation_id=conversation_id,
            account_id=account_id,
        )

    def create_backup(self, destination: str | Path) -> BackupVerification:
        return ArchiveBackupService.create_backup(self.repository, destination)

    @staticmethod
    def verify_backup(path: str | Path) -> BackupVerification:
        return ArchiveBackupService.verify(path)

    @staticmethod
    def restore_backup(source: str | Path, destination: str | Path) -> BackupVerification:
        return ArchiveBackupService.restore(source, destination)

    def retain_source(self, content: bytes) -> dict:
        return self.repository.retain_source(content)

    def purge_source(self, source_ref: str) -> bool:
        return self.repository.purge_source(source_ref)
