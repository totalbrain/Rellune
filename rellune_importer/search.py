from __future__ import annotations

from dataclasses import dataclass

from .models import Conversation
from .persistence import SQLiteRepository


@dataclass(frozen=True)
class SearchHit:
    conversation_id: str
    message_id: str
    provider: str
    title: str | None
    role: str
    snippet: str


class SearchService:
    """Application boundary for FTS search and canonical result resolution."""

    def __init__(self, repository: SQLiteRepository):
        self.repository = repository

    def search(
        self,
        query: str,
        *,
        account_id: str = "local-account",
        provider: str | None = None,
        project: str | None = None,
        tag: str | None = None,
        limit: int = 20,
    ) -> list[SearchHit]:
        if not query.strip():
            return []
        if limit < 1:
            return []
        clauses = ["search_index MATCH ?", "account_id = ?", "lifecycle = 'active'"]
        params: list[object] = [query, account_id]
        if provider is not None:
            clauses.append("provider = ?")
            params.append(provider)
        if project is not None:
            clauses.append("EXISTS (SELECT 1 FROM conversation_projects cp JOIN projects p ON p.local_id = cp.project_id WHERE cp.conversation_id = search_index.conversation_id AND p.name = ? AND p.lifecycle = 'active')")
            params.append(project)
        if tag is not None:
            clauses.append("EXISTS (SELECT 1 FROM conversation_tags ct JOIN tags t ON t.local_id = ct.tag_id WHERE ct.conversation_id = search_index.conversation_id AND t.name = ? AND t.lifecycle = 'active')")
            params.append(tag)
        params.append(min(limit, 100))
        rows = self.repository.connection.execute(
            f"""SELECT conversation_id, message_id, provider, title, role,
                       snippet(search_index, 6, '[', ']', ' … ', 12) AS snippet
                FROM search_index
                WHERE {' AND '.join(clauses)}
                ORDER BY rank
                LIMIT ?""",
            params,
        ).fetchall()
        hits: list[SearchHit] = []
        for row in rows:
            conversation = self.repository.get_conversation(row["conversation_id"])
            if conversation is None or conversation.lifecycle != "active":
                continue
            hits.append(SearchHit(
                conversation_id=conversation.local_id,
                message_id=row["message_id"],
                provider=conversation.provider,
                title=conversation.title,
                role=row["role"],
                snippet=row["snippet"],
            ))
        return hits

    def browse_conversation(self, conversation_id: str) -> Conversation | None:
        conversation = self.repository.get_conversation(conversation_id)
        if conversation is None or conversation.lifecycle != "active":
            return None
        return conversation

    def rebuild(self) -> int:
        return self.repository.rebuild_search_index()
