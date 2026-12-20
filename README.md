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

## Stage 4 implementation

The `rellune_importer` package implements the import/normalization boundary described in
`docs/architecture/Import-Export-Architecture.md`:

- `ChatGPTAdapter` and `GrokAdapter` keep provider parsing separate from the canonical model.
- `ReferenceFixtureAdapter` provides a provider-neutral reference target for development and regression tests; `VirtualProviderAdapter` remains a compatibility alias.
- `ImportPipeline` computes an input fingerprint, assigns an import run identity, processes records incrementally, and returns actionable summaries.
- Source identifiers, source records, unknown roles/content, and mapping warnings are preserved as provenance/extensions rather than silently discarded.
- Conversation-level duplicate detection makes re-importing the same provider archive safe.
- `ImportPipeline.validate()` checks normalized relationships and message ordering.

Run the stage 4 tests from this directory with:

```text
python -m unittest discover -s tests -v
```

Run the local stage 7 harness after installing the package:

```text
python -m rellune_importer.cli --database archive.sqlite3 search "keyword"
python -m rellune_importer.cli --database archive.sqlite3 rebuild
python -m rellune_importer.cli --database archive.sqlite3 project "Launch"
python -m rellune_importer.cli --database archive.sqlite3 export export.json
python -m rellune_importer.cli --database archive.sqlite3 backup archive.backup.sqlite3
python -m rellune_importer.cli --database archive.sqlite3 restore archive.backup.sqlite3 restored.sqlite3
python -m rellune_importer.cli --database archive.sqlite3 retain sanitized-export.json
```

Fixtures in tests are sanitized and synthetic. Real exports must remain outside
the repository. The next MVP gate is documented in
[Real export validation](docs/development/REAL-EXPORT-VALIDATION.md).

Stage 7 notes: the SQLite store is authoritative; FTS5 and export files are
derived and rebuildable. Organization is account-scoped and many-to-many.
Export format `1.0` is provider-independent and includes a loss report. Delete
removes canonical rows and their search projection. Raw-source retention is
opt-in, hash-addressed, size-limited, and stored below the managed directory.
See [Stage 7 release checklist](docs/development/Stage-7-Release-Checklist.md).

## Project management and contribution

- [Development lifecycle](docs/DEVELOPMENT-LIFECYCLE.md) — branches, versioning, releases, and definition of done.
- [Branch and Actions workflow](docs/development/BRANCH-AND-ACTIONS-WORKFLOW.md) — branch promotion, CI, release gates, and code/documentation synchronization.
- [Project governance](docs/PROJECT-GOVERNANCE.md) — GitHub Project statuses, fields, labels, and decision policy.
- [Contributing guide](CONTRIBUTING.md) — setup, tests, privacy rules, and pull requests.
- [Changelog](CHANGELOG.md) — release history.
- [SEO and visual asset guide](docs/SEO-AND-VISUAL-ASSETS.md) — references, keywords, alt text, and image placeholders.

The current release is an alpha technical preview, not the finished MVP. The
next milestone is real-export validation; only after that gate passes should
API/UI productization, provider expansion, and knowledge features be treated as
post-MVP work. MCP/A2A and hosted multi-tenancy remain outside the MVP until an
ADR changes that boundary.

## **Windows one-click installation**

> **The recommended Windows installation is one-click:**
>
> 1. Open the latest GitHub Release.
> 2. Download `Rellune-*-Windows-x64-Setup.exe`.
> 3. **Double-click the `.exe` and follow the installer.**
>
> **No separate Python installation is required.** The installer includes the
> Python runtime, installs Rellune for the current Windows user, and creates a
> Start Menu shortcut for the CLI help. A SHA-256 checksum file is published
> next to the installer for local integrity verification.

After installation, run Rellune from a terminal with commands such as
`rellune --database archive.sqlite3 search "keyword"`. The installer packages
the current CLI; a graphical user interface is not part of this Alpha preview.

For maintainers building locally, install Inno Setup 6 and run:

```powershell
python -m pip install pyinstaller
.\scripts\windows\build-installer.ps1
```

## GitHub project bootstrap

Repository owners can configure the public repository, SEO metadata, labels,
milestones, the `RellunePrj` Project with table/Kanban/roadmap views, issue
mapping, wiki pages, and stacked-PR support after authenticating the GitHub CLI:

```bash
gh auth login -h github.com
gh auth setup-git
MAKE_PUBLIC=1 ./scripts/github/bootstrap-project.sh
./scripts/github/protect-branches.sh
```

The bootstrap script is safe to rerun for existing labels, milestones, project
fields, views, and wiki pages. Run `protect-branches.sh` after bootstrap to
require pull requests, code-owner review, CI checks, linear history, and to
disable force-push and branch deletion on the release branches.
