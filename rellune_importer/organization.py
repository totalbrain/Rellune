from __future__ import annotations

from .persistence import SQLiteRepository


class OrganizationService:
    """Account-scoped project/tag operations."""

    def __init__(self, repository: SQLiteRepository):
        self.repository = repository

    def create_project(self, name: str, *, account_id: str = "local-account") -> str:
        return self.repository.create_organization("project", name, account_id)

    def create_tag(self, name: str, *, account_id: str = "local-account") -> str:
        return self.repository.create_organization("tag", name, account_id)

    def organize(self, conversation_id: str, *, project_ids=(), tag_ids=(), account_id: str = "local-account") -> dict:
        return self.repository.organize(conversation_id, project_ids=project_ids, tag_ids=tag_ids, account_id=account_id)
