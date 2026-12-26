# Rellune — System Architecture

**Status:** Current baseline
**Decision status:** Baseline for MVP implementation; Stage 5 selects the local runtime choices

## Scope

This document defines the logical architecture baseline for the MVP. The concrete
technology and runtime selection is recorded in
`docs/development/Stage-5-Technology-and-Runtime-Architecture.md` and ADR-007.
The MVP is local-first: imported data and indexes are stored locally, and no
remote service or public API is required.

## Logical flow

![Rellune local-first system architecture](../assets/architecture/rellune-system-architecture.svg)

*Figure: Provider-specific adapters and the import pipeline map exports into the canonical model. SQLite stores canonical records; the FTS5 index is derived and rebuildable. See the logical flow below for application services and versioned export.*

```text
Provider export
      |
      v
Provider adapter (provider-specific)
      |
      v
Import application service
  validate -> normalize -> preserve provenance -> detect duplicates
      |
      v
Canonical domain model (provider-independent)
      |----------------+------------------+
      v                v                  v
 Local persistence  Search index      Versioned export
      |
      v
Query and organization services
  browse / filter / tag / project / delete
      |
      v
Local user interface
```

## Component responsibilities

| Component | Responsibility |
|---|---|
| Provider adapter | Parse one provider's export format and emit normalized input plus provenance. |
| Import pipeline | Validate, normalize, detect duplicates, report warnings, and process incrementally. |
| Canonical model | Represent provider-independent conversations, messages, branches, artifacts, projects, tags, and provenance. |
| Persistence | Store canonical records and privacy-controlled source data. |
| Search index | Provide full-text search and filters across authorized records. |
| Application services | Own import, search, browse, organize, export, and deletion use cases. |
| Local user interface | Present application services without owning domain or provider rules. |

Provider adapters may depend on provider-specific formats only. Search indexes are derived data and never the source of truth. Export reads canonical records and provenance through application services. Future protocols and provider integrations must use application services rather than internal storage structures.

## Runtime and trust boundaries

- Imported archives and conversation content are untrusted input. Parsing, validation, and size/resource limits happen before persistence.
- The canonical store is the source of truth; indexes, previews, and export bundles are rebuildable or replaceable derived data.
- Privacy and deletion are enforced across canonical records, search indexes, retained source data, and derived artifacts.
- No network listener, remote synchronization, external authorization flow, or multi-tenant boundary is required for the MVP.

## MVP service contracts

The first implementation should expose internal application-service contracts for:

1. `importArchive(provider, input, options) -> ImportSummary`;
2. `search(query, filters) -> SearchResults`;
3. `browseConversation(id) -> ConversationView`;
4. `organize(id, project/tag changes) -> OrganizationResult`;
5. `exportArchive(selection, formatVersion) -> ExportReport`; and
6. `deleteData(scope) -> DeletionReport`.

These are internal use-case boundaries, not a commitment to a public HTTP API. The exact programming-language types remain an implementation concern.

## MVP boundaries

The MVP requires local persistence, full-text search, deterministic import, duplicate detection, organization, deletion, and versioned archive export. It does not require a public API, remote multi-tenant deployment, live synchronization, MCP, A2A, knowledge graphs, AI memory synchronization, cross-provider context injection, or remote agent workflows. Those are follow-on capabilities.

## Cross-cutting requirements

User data is private by default. Imports must be repeatable, operations should be observable, failures should be actionable, and deletion/export behavior must be documented. Secrets and personal exports must never be committed to the repository.
