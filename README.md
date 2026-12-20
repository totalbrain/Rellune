# Rellune — Local-First AI Conversation Archive

Rellune is a local-first, privacy-aware, provider-independent archive for
importing, organizing, searching, exporting, and preserving AI conversation
histories. The current development baseline targets ChatGPT and Grok and uses
Python, SQLite, and FTS5.

**Keywords:** AI conversation archive, ChatGPT export importer, Grok export
importer, SQLite conversation search, FTS5, provider-independent archive,
AI data portability, local-first knowledge archive.

[![Documentation](https://github.com/totalbrain/rellune/actions/workflows/docs.yml/badge.svg)](https://github.com/totalbrain/rellune/actions/workflows/docs.yml)
[![License](https://img.shields.io/github/license/totalbrain/rellune)](LICENSE)

## Project status

Rellune is currently an **Alpha technical preview**, not a validated MVP.
The real-export validation gates for ChatGPT and Grok remain open. The
repository's default `main` branch is intentionally documentation-only until
the MVP Beta candidate is accepted. Product source and executable tests are
maintained on `develop`; candidate code is validated on `alpha`.

For the current status and exact branch boundaries, see
[Project Status](docs/development/PROJECT-STATUS.md) and
[Branch and Documentation Governance](docs/development/BRANCH-AND-DOCUMENTATION-GOVERNANCE.md).

## Product vision and scope

The [Product Vision](docs/product/VISION.md) and
[Capability Catalog](docs/product/CAPABILITY.md) describe the long-term
direction. The [Product Definition](docs/product/Product-Definition.md) is
authoritative for current MVP scope. Proposals in the wider capability catalog
do not automatically expand the MVP.

The first release aims to import ChatGPT and Grok conversation exports,
normalize them into a provider-independent model, and make the archive
searchable and browsable while preserving provenance and source-specific data.

## Documentation

- [Product Vision](docs/product/VISION.md)
- [Capability Catalog](docs/product/CAPABILITY.md)
- [Product Definition](docs/product/Product-Definition.md)
- [System Architecture](docs/architecture/System-Architecture.md)
- [Canonical Data Model](docs/architecture/Canonical-Data-Model.md)
- [Import/Export Architecture](docs/architecture/Import-Export-Architecture.md)
- [Interoperability Architecture](docs/architecture/Interoperability-Architecture.md)
- [Architecture Decision Records](docs/decisions/)
- [Development Lifecycle](docs/DEVELOPMENT-LIFECYCLE.md)
- [Branch and Documentation Governance](docs/development/BRANCH-AND-DOCUMENTATION-GOVERNANCE.md)
- [Branch and Actions Workflow](docs/development/BRANCH-AND-ACTIONS-WORKFLOW.md)
- [Project Status](docs/development/PROJECT-STATUS.md)
- [Contributor Quickstart](CONTRIBUTOR-QUICKSTART.md)
- [Full Contributing Guide](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)
<<<<<<< HEAD

## Contributing

External contributors should use Fork & Pull and target `develop`. You do not
need to manage Alpha, Beta, or Main branches. Start with the
[Contributor Quickstart](CONTRIBUTOR-QUICKSTART.md).

Keep real personal exports, secrets, tokens, and private attachments outside
the repository. Only synthetic or demonstrably sanitized fixtures may be
committed.

## Development source

The current product implementation is maintained on the `develop` branch.
This documentation-first `main` branch intentionally does not contain product
source, executable product tests, packaging scripts, or development scripts
before MVP Beta acceptance. To inspect the implementation, switch to
[develop](https://github.com/totalbrain/rellune/tree/develop).
=======
>>>>>>> b415bb2 (docs(governance): establish branch and documentation policy)

## Contributing

External contributors should use Fork & Pull and target `develop`. You do not
need to manage Alpha, Beta, or Main branches. Start with the
[Contributor Quickstart](CONTRIBUTOR-QUICKSTART.md).

<<<<<<< HEAD
- `ChatGPTAdapter` and `GrokAdapter` keep provider parsing separate from the canonical model.
- `ReferenceFixtureAdapter` provides a provider-neutral reference target for development and regression tests; `VirtualProviderAdapter` remains a compatibility alias.
- `ImportPipeline` computes an input fingerprint, assigns an import run identity, processes records incrementally, and returns actionable summaries.
- Source identifiers, source records, unknown roles/content, and mapping warnings are preserved as provenance/extensions rather than silently discarded.
- Conversation-level duplicate detection makes re-importing the same provider archive safe.
- `ImportPipeline.validate()` checks normalized relationships and message ordering.
=======
Keep real personal exports, secrets, tokens, and private attachments outside
the repository. Only synthetic or demonstrably sanitized fixtures may be
committed.
>>>>>>> b415bb2 (docs(governance): establish branch and documentation policy)

## Development source

The current product implementation is maintained on the `develop` branch.
This documentation-first `main` branch intentionally does not contain product
source, executable product tests, packaging scripts, or development scripts
before MVP Beta acceptance. To inspect the implementation, switch to
[develop](https://github.com/totalbrain/rellune/tree/develop).
