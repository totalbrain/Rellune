# Rellune — MVP Roadmap

**Status:** Current baseline
**Basis:** Product Definition and current repository handoff

## 2. Product & Architecture Baseline

- Final MVP scope document.
- Logical system architecture.
- MVP, V1, and Future boundaries.
- Decision records and documentation consistency checks.

## 3. Canonical Data Model

**Status:** Design complete; implementation validation continues in stages 4 and 5.

- User / Account / Provider.
- Conversation / Message / Branch.
- Attachment / Artifact.
- Project / Tag.
- Source metadata / Provenance.
- Tool calls and provider-specific data.
- Versioning and schema evolution.

## 4. Import & Normalization

**Status:** Baseline implementation complete; validation against real sanitized exports remains before schema freeze.

- Inspect the real ChatGPT export format.
- Inspect the real Grok export format.
- Design provider adapters.
- Validation and error handling.
- Idempotency and duplicate detection.
- Preserve information that cannot be normalized.

## 5. Technology & Runtime Architecture

**Status:** Selected for MVP implementation; see [Stage 5 — Technology and runtime architecture](Stage-5-Technology-and-Runtime-Architecture.md) and [ADR-007](../decisions/ADR-007-MVP-Local-Runtime.md).

- Backend and frontend.
- Database and search.
- File/object storage.
- API and application services.
- Cost and deployment feasibility.
- Select the simplest architecture suitable for the MVP.

## 6. Development Plan

**Status:** Complete; implementation-ready plan recorded in [Stage 6 — Development plan](Stage-6-Development-Plan.md).

- Define epics and tasks.
- Map dependency order.
- Define acceptance criteria for each capability.
- Define essential tests.
- Prepare the implementation plan for Codex.

## 7. MVP Implementation & Validation

**Status:** Alpha technical preview. Stage 7 core implementation and synthetic
release checks are complete, but MVP validation against real sanitized ChatGPT
and Grok exports is still open; see [Real export validation](REAL-EXPORT-VALIDATION.md).

- Implement import.
- Implement persistence.
- Implement search and browsing.
- Implement project and tag management.
- Implement export.
- Test with real and large archives.

### Stage 7 implementation status

| Slice | Status | Delivered |
|---|---|---|
| E0/E1 | Complete | SQLite schema, transactions, persistence and migration baseline |
| E2 | Complete | Durable import runs, duplicate-safe ChatGPT/Grok import |
| E3 | Complete | FTS5 projection, lifecycle-safe search/browse, rebuild |
| E4 | Complete | Account-scoped projects/tags, many-to-many organization and filters |
| E5 | Complete | Deterministic canonical archive export v1.0 with loss report |
| E6 | Complete (MVP default) | Canonical/index deletion and SQLite backup; raw retention remains opt-in boundary |
| E7 | Prototype gate complete | Synthetic fixtures, migration/recovery, backup/restore, retention, and release scaffolding; real-export validation remains |

## Working rules

- Do not expand the MVP without a documented product decision.
- Do not remove prior decisions without recording the reason.
- Keep documentation ahead of code only where it provides implementation-ready design or technical specifications.
- Evaluate technology by cost, complexity, maintainability, and product value.
- Every stage must produce a concrete, reusable output.
- Automate execution wherever practical to minimize manual interaction.

MCP and A2A remain outside the executable MVP unless the scope is explicitly changed through an ADR.

## 8. Stage 8 — Local Product Surface

**Target:** Turn the stable local core into a usable product surface without
expanding the MVP runtime boundary.

- Expose stable **in-process application-service contracts** for import,
  search, browse, organize, export, delete, validate, backup, and restore.
- Add a minimal local UI that calls application services; keep provider
  adapters and persistence behind those service boundaries.
- Surface warnings, provenance, migration state, retention state, and
  actionable failures.
- Keep the initial MVP archive/account boundary explicit and documented.
- Improve backup/restore workflows, verification reports, and backup rotation
  documentation without enabling retention silently.

**Explicit MVP exclusion:** no public HTTP API, network listener, hosted
database, MCP/A2A service, or remote integration is required. This follows
[ADR-007](../decisions/ADR-007-MVP-Local-Runtime.md). A local HTTP adapter may
be reconsidered only through a separate product decision and ADR after a
validated use case.

Multiple local archives and explicit account selection are a **V1** capability,
not a prerequisite for the initial MVP. Track this work in
[Issue #6](https://github.com/totalbrain/Rellune/issues/6) and the
[ V1 product epic #31 ](https://github.com/totalbrain/Rellune/issues/31).

Acceptance criteria: a new user can install the local application, import a
sanitized ChatGPT or Grok export, search and organize it, export it, and verify
a restore from backup through the supported local product interface without
importing internal Python modules. The MVP release gate still requires the
real-export validation in Issue #13.

## 9. Stage 9 — Provider expansion

**Target:** Expand coverage without weakening the canonical contract.

- Add Claude, Gemini, and other providers behind isolated adapters.
- Add shared adapter contract tests and a provider capability matrix.
- Preserve branches, attachments, artifacts, and tool calls more completely.
- Add sanitized provider fixtures and migration notes for each format.

Acceptance criteria: each provider has documented capabilities, malformed-input
behavior, deterministic identity rules, and the same privacy/test gates as the
initial adapters.

## 10. Stage 10 — Knowledge features

**Target:** Make the archive useful as a user-owned knowledge base.

- Conversation summarization and topic/entity extraction.
- Project/tag suggestions with explicit user confirmation.
- Optional semantic search and embeddings.
- Knowledge graph projections and context packaging for other assistants.

Acceptance criteria: derived knowledge is traceable to canonical messages,
rebuildable, opt-in, privacy-aware, and never silently replaces source data.
