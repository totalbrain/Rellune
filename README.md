# Rellune — Local-First AI Conversation Archive

Rellune is a local-first, privacy-aware, provider-independent archive for importing, organizing, searching, exporting, and preserving AI conversation histories. The current development baseline targets ChatGPT and Grok and uses Python, SQLite, and FTS5.

**Keywords:** AI conversation archive, ChatGPT export importer, Grok export importer, SQLite conversation search, FTS5, provider-independent archive, AI data portability, local-first knowledge archive.

[![Documentation](https://github.com/totalbrain/rellune/actions/workflows/docs.yml/badge.svg)](https://github.com/totalbrain/rellune/actions/workflows/docs.yml)
[![License](https://img.shields.io/github/license/totalbrain/rellune)](LICENSE)

## Project status

Rellune is currently an **Alpha technical preview**, not a validated MVP.

The real-export validation gates for ChatGPT and Grok remain open. The repository's default `main` branch is intentionally documentation-only until the MVP Beta candidate is accepted.

Product source and executable tests are maintained on `develop`; candidate code is validated on `alpha`.

For the current status and exact branch boundaries, see:

- [Project Status](docs/development/PROJECT-STATUS.md)
- [Branch and Documentation Governance](docs/development/BRANCH-AND-DOCUMENTATION-GOVERNANCE.md)
- [Development Lifecycle](docs/DEVELOPMENT-LIFECYCLE.md)

## Product vision and scope

The [Product Vision](docs/product/VISION.md) and [Capability Catalog](docs/product/CAPABILITY.md) describe Rellune's long-term direction.

The [Product Definition](docs/product/Product-Definition.md) is authoritative for the current MVP scope. Proposals in the wider capability catalog do not automatically expand the MVP.

The first release aims to:

- Import ChatGPT and Grok conversation exports.
- Normalize provider-specific data into a provider-independent canonical model.
- Preserve provenance and source-specific information.
- Provide searchable and browsable local archives.
- Support reliable export and data portability.

The immediate product milestone is real-export validation. API/UI productization, additional providers, and knowledge-management capabilities remain subject to subsequent roadmap decisions.

## Current implementation

### Import and normalization — Stage 4

The `rellune_importer` package implements the import and normalization boundary described in [Import/Export Architecture](docs/architecture/Import-Export-Architecture.md).

Current implementation components include:

- `ChatGPTAdapter` and `GrokAdapter` keep provider-specific parsing separate from the canonical model.
- `ReferenceFixtureAdapter` provides a provider-neutral reference target for development and regression tests; `VirtualProviderAdapter` remains a compatibility alias.
- `ImportPipeline` computes an input fingerprint, assigns an import run identity, processes records incrementally, and returns actionable summaries.
- Source identifiers, source records, unknown roles/content, and mapping warnings are preserved as provenance/extensions rather than silently discarded.
- Conversation-level duplicate detection makes re-importing the same provider archive safe.
- `ImportPipeline.validate()` checks normalized relationships and message ordering.

Run the Stage 4 tests from the repository root:

```bash
python -m unittest discover -s tests -v
```

### Local archive harness — Stage 7

The local Stage 7 harness provides command-line access to the archive and its management operations.

After installing the package, the following commands demonstrate the available CLI workflows:

```bash
python -m rellune_importer.cli --database archive.sqlite3 search "keyword"

python -m rellune_importer.cli --database archive.sqlite3 rebuild

python -m rellune_importer.cli --database archive.sqlite3 project "Launch"

python -m rellune_importer.cli --database archive.sqlite3 export export.json

python -m rellune_importer.cli --database archive.sqlite3 backup archive.backup.sqlite3

python -m rellune_importer.cli --database archive.sqlite3 restore archive.backup.sqlite3 restored.sqlite3

python -m rellune_importer.cli --database archive.sqlite3 retain sanitized-export.json
```

Key Stage 7 architectural characteristics:

- SQLite is the authoritative archive store.
- FTS5 indexes and export files are derived and rebuildable.
- Organization is account-scoped and many-to-many.
- Export format `1.0` is provider-independent and includes a loss report.
- Delete operations remove canonical records and their corresponding search projections.
- Raw-source retention is opt-in, hash-addressed, size-limited, and stored below the managed directory.

For implementation details and acceptance checks, see the [Stage 7 Release Checklist](docs/development/Stage-7-Release-Checklist.md).

### Validation and next milestone

The next MVP gate is documented in [Real Export Validation](docs/development/REAL-EXPORT-VALIDATION.md).

Fixtures in tests are synthetic and sanitized. Real personal exports, secrets, tokens, and private attachments must remain outside the repository.

Passing automated tests or maintaining provider adapters does not establish successful real-export validation.

## Architecture and technical documentation

The following documents describe the system's architecture, data model, and technical boundaries:

- [System Architecture](docs/architecture/System-Architecture.md)
- [Canonical Data Model](docs/architecture/Canonical-Data-Model.md)
- [Import/Export Architecture](docs/architecture/Import-Export-Architecture.md)
- [Interoperability Architecture](docs/architecture/Interoperability-Architecture.md)
- [Architecture Decision Records](docs/decisions/)

## Project management and development governance

Rellune uses purpose-specific branches with explicit responsibilities and promotion boundaries.

- `develop`: Complete product development, source code, tests, documentation, and development tools.
- `alpha`: Alpha candidate code and validation.
- `beta`: Documentation and permitted configuration only.
- `main`: Official documentation and project information only.

Branch promotion and release decisions must follow the documented governance process. Implementation access does not automatically grant approval or release authority.

Relevant documents:

- [Development Lifecycle](docs/DEVELOPMENT-LIFECYCLE.md)
- [Branch and Documentation Governance](docs/development/BRANCH-AND-DOCUMENTATION-GOVERNANCE.md)
- [Branch and Actions Workflow](docs/development/BRANCH-AND-ACTIONS-WORKFLOW.md)
- [Project Status](docs/development/PROJECT-STATUS.md)
- [Project Governance](docs/PROJECT-GOVERNANCE.md)
- [SEO and Visual Asset Guide](docs/SEO-AND-VISUAL-ASSETS.md)

## Contributing

External contributors should use **Fork & Pull** and target `develop`.

Contributors do not need to manage Alpha, Beta, or Main branches.

Start with the [Contributor Quickstart](CONTRIBUTOR-QUICKSTART.md) or consult the [Full Contributing Guide](CONTRIBUTING.md).

### Security and privacy requirements

- Never commit real personal exports or private conversation histories.
- Keep secrets, credentials, API tokens, and private attachments outside the repository.
- Only synthetic or demonstrably sanitized fixtures may be committed.
- Preserve provider-specific source information and provenance when contributing to import or normalization components.

## Development source

The current product implementation is maintained on the `develop` branch.

This documentation-first `main` branch intentionally does not contain product source, executable product tests, packaging scripts, or development scripts before MVP Beta acceptance.

To inspect the implementation, switch to [develop](https://github.com/totalbrain/rellune/tree/develop).

## Project roadmap and future capabilities

Rellune's longer-term direction includes:

- Additional provider adapters and interoperability.
- Traceable knowledge extraction and decision preservation.
- Semantic search and knowledge graph evaluation.
- Context packaging and cross-platform conversation handoff.
- Hybrid retrieval and context management.
- Developer APIs and integration capabilities.
- Personal knowledge and memory infrastructure.

These capabilities are governed by the product roadmap and are not automatically part of the current MVP.

MCP/A2A integration and hosted multi-tenancy remain outside the MVP unless an Architecture Decision Record explicitly changes that boundary.

## Project history

- [Changelog](CHANGELOG.md) — release and implementation history.
- [GitHub Issues](https://github.com/totalbrain/Rellune/issues) — development tasks and tracked decisions.
- [GitHub Discussions](https://github.com/totalbrain/Rellune/discussions) — project discussion and proposals.

---

Rellune aims to preserve not only AI conversations, but also the knowledge, decisions, context, and intellectual work accumulated through them.

The immediate priority is a reliable, privacy-aware, provider-independent local archive validated against real provider exports.