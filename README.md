# Rellune — Local-First AI Conversation Archive

Rellune is a local-first, privacy-aware, provider-independent AI conversation archive for importing, organizing, searching, exporting, and preserving ChatGPT and Grok conversation histories. It uses Python, SQLite, and FTS5 so users own the archive and can rebuild derived data without a hosted service.

**Keywords:** AI conversation archive, ChatGPT export importer, Grok export importer, SQLite conversation search, FTS5, provider-independent archive, AI data portability, local-first knowledge archive.

[![CI](https://github.com/totalbrain/rellune/actions/workflows/ci.yml/badge.svg)](https://github.com/totalbrain/rellune/actions/workflows/ci.yml)
[![Latest release](https://img.shields.io/github/v/release/totalbrain/rellune)](https://github.com/totalbrain/rellune/releases)
[![License](https://img.shields.io/github/license/totalbrain/rellune)](LICENSE)

![Local-first Rellune architecture from provider adapters to SQLite and FTS5](docs/assets/architecture-overview.svg)
*Figure: Placeholder for the Rellune architecture diagram; replace this SVG with a final diagram while preserving the alt text.*

## Product vision and long-term capabilities

The [Product Vision and Capability Catalog](docs/product/PRODUCT-VISION-AND-CAPABILITY-CATALOG.md) describes the broader direction beyond the current MVP: provider-independent AI conversation management, knowledge extraction, context portability, optional cloud and S3-compatible storage, integrations, and the contributor ecosystem. Its proposals do not change the current MVP scope.

Have a product or technical idea? [Submit an idea](https://github.com/totalbrain/rellune/issues/new?template=idea.yml) or start a [GitHub Discussion](https://github.com/totalbrain/rellune/discussions). Proposals are triaged and tracked; submission does not guarantee acceptance or implementation.

## MVP target

The first release focuses on importing conversation exports from ChatGPT and Grok, normalizing them into a common model, and making the archive searchable and easy to browse.

The planned MVP should establish a durable foundation for:

- conversation portability and user-owned exports;
- cross-provider search and filtering;
- project, tag, and source organization;
- preservation of message metadata and linked artifacts;
- future knowledge extraction and context synchronization.

## Repository layout

```text
docs/
  product/
    VISION.md
    CAPABILITY.md
    Product-Definition.md
    PRODUCT-VISION-AND-CAPABILITY-CATALOG.md
  architecture/
    System-Architecture.md
    Canonical-Data-Model.md
    Interoperability-Architecture.md
    Import-Export-Architecture.md
  decisions/
    ADR-*.md
  development/
    MVP-Roadmap.md
    PROJECT-STATUS.md
    BRANCH-AND-ACTIONS-WORKFLOW.md
    Stage-5-Technology-and-Runtime-Architecture.md
    Stage-6-Development-Plan.md
```

## Status

Current phase: **alpha technical preview**. The local service foundation,
synthetic fixtures, CLI, project governance, and release automation are
implemented. Rellune is not yet a validated MVP because real sanitized
ChatGPT and Grok exports have not passed the full import, preservation,
duplicate, warning, and round-trip validation gate.

Initial providers: ChatGPT and Grok.

Product documentation:

- [Product Vision](docs/product/VISION.md) — strategic direction and principles.
- [Capability Catalog](docs/product/CAPABILITY.md) — capability definitions, status, and dependencies.
- [Product Definition](docs/product/Product-Definition.md) — authoritative current MVP scope.
- [Product & Engineering Handoff](docs/product-handoff.md) — initial handoff.
See [Stage 5 — Technology and runtime architecture](docs/development/Stage-5-Technology-and-Runtime-Architecture.md)
for the selected local SQLite/FTS5 runtime and implementation boundaries.
See [Stage 6 — Development plan](docs/development/Stage-6-Development-Plan.md)
for the ordered epics, dependencies, acceptance criteria, and test plan.

Architecture documents:

- [Interoperability Architecture](docs/architecture/Interoperability-Architecture.md)
- [System Architecture](docs/architecture/System-Architecture.md)
- [Canonical Data Model](docs/architecture/Canonical-Data-Model.md)
- [Import/Export Architecture](docs/architecture/Import-Export-Architecture.md)
- [MVP Roadmap](docs/development/MVP-Roadmap.md)
- [Architecture Decision Records](docs/decisions/)

## Stage 4 implementation

The `rellune_importer` package implements the import/normalization boundary described in
`docs/architecture/Import-Export-Architecture.md`:

- `ChatGPTAdapter` and `GrokAdapter` keep provider parsing separate from the canonical model.
- `VirtualProviderAdapter` provides a provider-neutral reference target for development and regression tests.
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
