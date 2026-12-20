# Rellune — Capability Catalog

**Document type:** Living product capability taxonomy and register  
**Status:** Mixed: verified alpha baseline, documented baseline, proposed, and research items  
**Version:** 1.0.0 | **Prepared:** 2026-12-20

**Strategic authority:** [VISION.md](VISION.md)  
**Release authority:** [Product-Definition.md](Product-Definition.md) and accepted ADRs

> Inclusion in this catalog does not mean a capability is implemented, approved, funded, or committed to a release.

## 1. How to read this catalog

### 1.1 Status vocabulary

| Status | Meaning |
|---|---|
| **IMPLEMENTED — ALPHA** | Code exists in the repository/alpha preview; real-world validation may be incomplete. |
| **DOCUMENTED BASELINE** | Included in current product or architecture specifications; implementation may be partial. |
| **AGREED DIRECTION** | Repeatedly established as a goal, but not necessarily scoped for a release. |
| **PROPOSED** | Candidate capability requiring triage; not a commitment. |
| **RESEARCH NEEDED** | Depends on unresolved technical, provider, security, legal, cost, or demand evidence. |
| **DEFERRED** | Intentionally outside the current MVP boundary. |
| **REJECTED** | Considered and declined; retain rationale to avoid reopening without new evidence. |

Status is distinct from priority, workflow state, and release target. Track those separately in GitHub Project fields.

### 1.2 Classification labels

- **VISION** — issue/proposal that changes, clarifies, or challenges strategic product direction.
- **CAPABILITY** — proposal/work item describing a user-visible or system capability.
- **idea** — raw, untriaged idea intake.
- Existing **type:\***, **area:\***, **priority:\***, and **stage:\*** labels continue to classify execution work.

An issue may have both VISION and CAPABILITY only when it genuinely spans both. A raw idea normally starts with idea, then receives VISION or CAPABILITY after triage. Labels classify; they do not represent lifecycle state or release approval.

## 2. Current verified alpha baseline

The repository documents and implements an alpha local runtime with the following foundations. These claims remain subject to the real-export validation gate.

- Python local runtime and CLI.
- Provider-isolated ChatGPT and Grok adapters.
- Provider-neutral reference/virtual adapter for development and regression tests.
- Canonical import pipeline with validation, provenance, source identifiers, extensions, and mapping warnings.
- Input fingerprinting and import-run identity.
- Incremental/batched processing foundations.
- Duplicate-safe conversation import behavior.
- SQLite canonical persistence and schema migrations.
- SQLite FTS5 full-text search projection with rebuild support.
- Conversation browse/search and lifecycle-aware result resolution.
- Account-scoped projects and tags with many-to-many organization.
- Versioned provider-independent archive export (format 1.0) with loss report.
- Delete, backup, restore, and opt-in managed raw-source retention foundations.
- Synthetic fixtures, automated tests, CI, release automation, issue templates, and project governance.

**Validation gap:** representative sanitized ChatGPT and Grok exports have not passed the complete validation gate. Do not equate alpha implementation with production compatibility.

## 3. Capability domains

### CAP-01 — Import, ingestion, and export-format intelligence

**Goal:** make user-authorized AI exports understandable, repeatable, and loss-aware.

- Import ZIP, JSON, HTML, Markdown, CSV, and other supported containers where evidence exists.
- Detect provider, export generation, file layout, shards, manifests, and format variants.
- Provider adapters for ChatGPT and Grok initially; Claude, Gemini, and others later.
- Use official APIs/connectors only where documented and permitted.
- Parse conversation lists, mapping graphs, messages, branches, active paths, sessions, and metadata.
- Preserve roles, channels, recipients, model identifiers, timestamps, status, feedback, and provider IDs where available.
- Preserve ordered text, code, image, file, link, audio/video, structured, and unknown content parts.
- Preserve tool calls/results and browsing, code, file-search, and other interaction metadata where present.
- Associate attachments and generated artifacts with source messages/conversations.
- Reconcile manifests, library metadata, opaque asset pointers, and physical files.
- Detect missing assets, broken references, duplicate files, orphan nodes, malformed records, and unsupported types.
- Provide import preview, dry run, progress, warnings, and actionable errors.
- Process large archives incrementally with bounded memory; support safe retry, resumability where feasible, rollback, and idempotent re-import.
- Keep provider-specific parsing outside the canonical domain model.
- Preserve raw source evidence or source references under explicit retention controls.
- Generate provider compatibility reports and regression fixtures.
- Detect schema drift without treating undocumented schemas as stable contracts.
- Support selective import by account, provider, project, date, conversation, message, content part, or attachment where feasible.
- Compare exports from the same account to identify additions, removals, and changed records.

**Status:** ChatGPT/Grok adapter and pipeline foundations implemented in alpha; real-export validation open. Fine-grained selective import and preview proposed.

### CAP-02 — Canonical data model and source preservation

**Goal:** provide a provider-independent, versioned representation without erasing source-specific information.

**Domain concepts:** user/local account; provider/provider account; workspace/project/collection/folder; conversation/session; message/role/channel/content part; branch/parent-child edge/active path/alternate response; attachment/file/generated artifact/asset reference; tool call/result/external resource; import run/source archive/source record/provenance; tags/annotations/bookmarks/notes/feedback; cross-references; derived summary/topic/entity/decision/knowledge; schema/archive version/migration/history; provider extension namespaces.

**Preservation rules**
- Separate canonical semantics from provider-native structures.
- Preserve raw/unmapped fields or traceable source references where policy permits.
- Keep source identity distinct from local identity.
- Preserve timestamp precision and distinguish source time from import time.
- Do not flatten branches or multimodal content silently.
- Trace transformations and report unavoidable information loss.
- Treat derived knowledge as rebuildable, never as a replacement for source records.
- Version canonical schema and archive format independently.
- Define migration and compatibility policies before breaking changes.

**Status:** documented baseline; SQLite is current local persistence.

### CAP-03 — Archive management and organization

**Goal:** make large archives navigable and useful.

- Browse by provider, project, date, title, role, and content type.
- Filter by date range, model, branch, attachment presence, and import run.
- Create, rename, merge, and delete projects and tags; many-to-many assignment.
- Collections, folders, saved views, and smart filters.
- Pin, bookmark, favorite, archive, and soft-delete conversations.
- Add private notes and annotations to conversations/messages.
- Link related conversations and projects.
- View conversation timelines and branch trees.
- Inspect source metadata, import warnings, and provenance.
- Preview supported files and generated artifacts.
- Detect near-duplicates and repeated imports.
- Bulk-select and organize/export/delete records.
- Accessible keyboard navigation and low-friction interface.
- Multiple local archives and explicit account selection in a later product surface.

**Status:** browse/search and project/tag foundations implemented in alpha; rich UI, collections, annotations, saved views, and advanced bulk workflows proposed.

### CAP-04 — Search and retrieval

**Goal:** retrieve exact information across providers and, later, derived knowledge.

Capability ladder:
1. Full-text search over conversation titles and message text.
2. Filters by provider, date, project, tag, role, model, and artifact presence.
3. Result snippets, matched-message navigation, and highlighting.
4. Search within a conversation or project.
5. Search supported attachment text and extracted transcripts.
6. Search syntax, saved queries, and query history.
7. Optional semantic/vector search.
8. Hybrid lexical and semantic ranking.
9. Similar-conversation and related-topic discovery.
10. Natural-language questions over a selected archive with citations to source messages.
11. Cross-provider retrieval and context assembly.
12. Relevance feedback and user-controlled ranking.

Search must enforce archive/account scope and lifecycle state. Indexes are derived projections; canonical records remain authoritative. Embeddings and extracted text must be deletable and rebuildable according to retention policy.

**Status:** SQLite FTS5 exists in alpha; semantic and knowledge-aware retrieval deferred.

### CAP-05 — Knowledge extraction and personal knowledge management

**Goal:** convert conversations into useful, traceable knowledge without inventing facts or hiding uncertainty.

- Conversation/project summaries; topic and tag suggestions.
- Entity extraction/disambiguation and relationship extraction.
- Decision detection with rationale, alternatives, owner, date, and source messages.
- Open-question, task, and unresolved-issue extraction.
- Code snippet and reusable-solution indexing.
- Project decision timelines and evolving assumptions.
- Repeated-question, recurring-theme, and contradiction detection.
- Knowledge graph projections and graph exploration.
- Personal knowledge base from conversations and user-approved sources.
- Source-linked notes/citations down to message/content-part level.
- Confidence, extraction method/model, timestamp, and provenance on derived records.
- Human review, correction, merge, deletion, and recomputation after source/model changes.
- Export selected knowledge as Markdown, JSON, or context packages.

**Guardrails:** derived records must be labeled, source-linked, reviewable, and removable; they never silently rewrite source conversations.

**Status:** deferred until reliable preservation and search are validated.

### CAP-06 — Memory and cross-provider context continuity

**Goal:** reuse relevant context across providers without uncontrolled synchronization.

- User-controlled profile/context documents and project-specific context packs.
- Reusable instructions and preference sets.
- Explicitly approved memory items with provenance and review/expiry controls.
- Provider-neutral Markdown/JSON context bundles.
- Compare provider memory/instruction exports where available.
- Context versioning and change history.
- Context injection into supported AI clients through authorized integrations.
- Selective synchronization with explicit source-of-truth and conflict rules.
- Detect stale or contradictory context; exclude sensitive projects/conversations from sharing.

Separate archived facts, user-authored preferences, inferred profile data, and provider-native memory. Automatic bidirectional sync is research, not an MVP assumption.

**Status:** proposed/future; outside MVP.

### CAP-07 — Portable archive and interoperability

- Versioned provider-independent archive format and deterministic export/re-import.
- Export by provider, project, tag, date, conversation, or selected messages.
- JSON, Markdown, HTML, CSV, and archive bundles where semantics permit.
- Preserve provenance, branches, relationships, attachments, and loss reports.
- Provider-compatible export only where destination import is documented and tested.
- Round-trip tests, compatibility matrix, portable manifest, checksums, and integrity verification.
- Context packages for external assistants; CLI and future SDK.
- Clear report of unsupported/non-transferable provider data.

Do not claim native import compatibility for every provider without evidence.

**Status:** normalized export exists in alpha; richer selective export and provider-native round trips proposed.

### CAP-08 — Integrations, APIs, tools, and agents

- Stable in-process application/service interfaces.
- Local read-only API for search/retrieval if required by a product UI or external client.
- Optional local MCP Server for permission-scoped retrieval.
- Agent Skills/tool descriptions for supported workflows.
- OAuth/OIDC only when hosted or multi-user mode is justified.
- Optional MCP Client for consuming external MCP tools/resources.
- Curated integration catalog showing provider, capability, permissions, scopes, trust signals, setup, and compatibility.
- Fine-grained grants, explicit enable/disable, revocation, and audit events.
- Later A2A or other agent protocols only when a concrete use case warrants them.

MCP/A2A are adapters, not the canonical model. External tool output and imported content are untrusted data.

**Status:** API/MCP/A2A outside MVP; permission architecture and threat model required.

### CAP-09 — Storage, cloud, backup, and portability

| Mode | Description | Status |
|---|---|---|
| Local-only | SQLite and managed local files; no required network service | MVP baseline |
| User-owned cloud backup | Encrypted snapshots/backups in user-selected storage | Proposed |
| User-owned S3-compatible storage | Artifacts, retained sources, and backup bundles in an S3-compatible bucket | Proposed |
| Hosted database + object storage | Managed service for multi-device access | Future/research |
| Self-hosted server | User-operated services and chosen storage | Future/research |
| Hybrid sync | Local cache with remote state and offline behavior | Future/high complexity |

Candidate capabilities: storage abstraction for database/artifact/backup responsibilities; S3-compatible adapter; Google Drive or other user-owned backup through official OAuth and least-privilege scopes; client-side encryption before upload; snapshot upload/download; integrity checks; versioning; restore preview; user-controlled deletion; storage/transfer/egress visibility.

**Design warning:** copying a live SQLite database into a cloud drive is not a safe synchronization protocol. Start with encrypted snapshots/backups. Concurrent multi-device use requires separate conflict and change semantics.

**Status:** local SQLite is current baseline; cloud/S3/Drive/self-hosted/hosted modes proposed or research.

### CAP-10 — Privacy, security, and governance

- Private-by-default behavior and local-first baseline.
- Data ownership, export, minimization, and configurable raw-source retention.
- Encryption in transit/at rest for remote modes.
- User-controlled passphrase-derived keys for protected archives/fields, subject to cryptographic review.
- Selective record/field protection and on-demand decryption.
- Secure key lifecycle, rotation, backup, and loss/recovery warnings.
- Explicit treatment of plaintext indexes, metadata leakage, caches, logs, temporary files, backups, and crash dumps.
- Authentication, fine-grained authorization, tenant/account isolation, and audit if hosted mode is introduced.
- User-controlled retention/deletion across canonical records, derived indexes, and remote objects.
- Secret/token redaction in logs and issue reports.
- Safe handling of untrusted imports, prompt-injection content, path traversal, oversized archives, and archive bombs.
- Threat models for local MCP, remote APIs, and third-party integrations.
- Optional local privacy scanning for personal data/secrets before import; warnings are probabilistic, not guarantees.
- Optional malware scanning with explicit disclosure before third-party upload.
- Privacy impact assessment and legal review before hosted processing.

**Status:** baseline privacy requirements documented; encryption and scanning proposals require design/review.

### CAP-11 — Developer platform and extension ecosystem

- Documented adapter contract and SDK; provider capability matrix.
- Canonical schema and archive-format documentation.
- Sanitized fixture conventions and sample packs.
- Importer/exporter plugin interfaces; search/enrichment extension interfaces.
- Plugin manifest, version compatibility, permissions, and signing strategy.
- Example adapters, starter templates, conformance tests, compatibility certification.
- Public roadmap, issue tracking, contributor documentation, credits, and optional developer API.

Extensions must be sandboxed or permission-scoped; no plugin receives the full archive by default.

**Status:** proposed/future.

### CAP-12 — User experience and accessibility

- Guided import wizard with preview, progress, and warnings.
- Local archive selection/management and search-first home screen.
- Conversation and branch viewer; artifact preview/download.
- Project/tag navigation; import history and diagnostics.
- Backup/restore; export selection and loss report.
- Retention, privacy, encryption, and integration controls.
- Keyboard and screen-reader accessibility; responsive desktop/web interfaces.
- Localization and right-to-left support, including Persian.
- Novice mode and advanced diagnostics mode.

**Status:** product surface follows current CLI/local runtime; UI decisions remain separate.

### CAP-13 — Open-source trust and project governance

- Public source repository and documented license.
- Reproducible build strategy and signed releases where feasible.
- Build provenance/attestations connecting releases to source commits and CI.
- Independent code/security review and transparent vulnerability reporting.
- Clear privacy policy, data-flow documentation, and third-party processing disclosures.
- Explicit opt-in telemetry policy, or no telemetry.
- Public capability/status register distinguishing proposals from shipped features.
- Contributor recognition and DCO/CLA review where appropriate.

Open source alone does not prove that a distributed binary matches reviewed source. Build provenance and release verification are separate requirements.

**Status:** open-source project baseline; stronger binary/source verification proposed.

### CAP-14 — Commercial and ecosystem hypotheses

Potential models to validate: free local archive with optional convenience features; paid support or hosted deployment; team/organization plans; paid API or higher-volume integration tiers; enterprise/self-hosted support; authorized extension marketplace; grants, sponsorships, and community funding.

Do not charge users for basic access to their own archive or make export subscription-dependent. Do not resell third-party accounts/credentials without explicit provider authorization. Sponsorship must not influence security results or imply unsupported certification.

**Status:** research only; no business model commitment.

## 4. Additional user-proposed capabilities (2026-12)

### CAP-15 — Import preview and selective retention
Before persistence, inspect an archive and show providers, files, conversations, messages/content categories, metadata, attachments, and estimated counts/sizes. Let users choose Import, Ignore, or safe redaction at practical granularity. Save the selection policy and report exclusions.

Constraints: local preview by default; preserve unknown structures; explain dependencies; never silently break references; support dry run, cancellation, retry, and deterministic tests.

**Status:** proposed; UX and canonical granularity need design.

### CAP-16 — Privacy and secret detection before import
Run an optional local scan for likely personal information and secrets (email, phone, address, access tokens, credentials, financial identifiers, and configurable patterns). Show category, location, confidence, and explanation. Allow users to ignore or redact matching content before persistence.

Constraints: warnings are not guarantees; mask values in logs/UI; no third-party upload by default; evaluate false positives/negatives.

**Status:** proposed; scanner design and evaluation required.

### CAP-17 — User-controlled passphrase encryption
Allow users to protect an archive or selected content using a user-chosen passphrase. Derive keys with a vetted KDF; never use the raw passphrase directly as an encryption key. Use reviewed cryptographic libraries and authenticated encryption.

Constraints: define key ownership, unlock behavior, rotation, recovery/export, and irreversible loss when secrets are forgotten. Encryption at rest does not hide plaintext from a compromised endpoint or authorized process while unlocked.

**Status:** research needed; threat model and cryptographic review required before implementation.

### CAP-18 — Field-level protection and selective decryption
Allow selected records, messages, attachments, or content parts to be protected independently and decrypted only when explicitly requested. Apply the same policy to metadata, search indexes, caches, exports, backups, and derived data.

**Status:** proposed; depends on CAP-17 and canonical model/security design.

### CAP-19 — User-owned cloud storage and backup
Explore Google Drive and other user-controlled storage using official OAuth and least-privilege scopes. Start with encrypted snapshots/backups and restore preview rather than live SQLite file synchronization. Keep local-only operation fully usable.

**Status:** proposed; storage adapter, OAuth, versioning, conflict, and restore design required.

### CAP-20 — Open-source privacy-first operating commitment
Document that Rellune does not need to monetize, profile, or analyze private archive contents for its own business purposes. Any optional AI processing, hosted service, telemetry, or third-party access must be disclosed, minimized, and user-authorized. Basic archive access and export remain user-controlled.

**Status:** proposed product/governance principle; reconcile with license, privacy notice, telemetry policy, and operating practice.

### CAP-21 — MCP integration hub and authorized tool catalog
Explore an optional integration catalog and MCP client/connector layer for discovering and connecting third-party tools, while exposing Rellune retrieval through a permission-scoped MCP server when mature.

Constraints: keep domain model protocol-neutral; define per-tool scopes, user approval, revocation, audit, compatibility, and trust signals. Prefer official subscriptions and vendor-supported account connection. Account/credential resale requires explicit provider authorization and legal/terms review.

**Status:** research needed; outside MVP.

### CAP-22 — Security scanning and independent assurance partners
Explore local scanning, hash/reputation checks, or optional antivirus/anti-malware partners. Any online scan must disclose exactly what file is transmitted and obtain user action before upload. Report engine, timestamp, scope, limitations, and source report. A clean scan is not proof of safety; sponsorship must not influence findings.

**Status:** research only; privacy and vendor review required.

### CAP-23 — Official API-based provider synchronization
Where providers offer official, permitted APIs or user-authorized export mechanisms, explore incremental import/sync with scoped consent, duplicate detection, retry, import history, and disconnect/revoke. Preserve manual export as fallback and document provider-specific coverage gaps.

Constraints: no default scraping of private interfaces or bypassing access controls; credentials must not enter logs or repository.

**Status:** research needed; provider-by-provider capability and terms matrix required.

### CAP-24 — Developer project knowledge vault
Consolidate authorized project knowledge from conversations, repositories, code, architecture decisions, specifications, debugging notes, documentation, and issue/PR discussions. Organize by project; preserve repository/branch/commit/file/line and conversation/message provenance; support lexical then semantic retrieval; generate bounded context packs and permission-scoped retrieval for Codex and other coding assistants.

Constraints: distinguish current source-of-truth code from historical suggestions; flag stale material; exclude secrets/private sources according to policy; treat imported code/text as untrusted; never inject the entire archive by default.

**Status:** proposed post-MVP candidate; source connectors, freshness, access control, and retrieval evaluation required.

## 5. Roadmap mapping (planning hypothesis)

| Horizon | Intended outcome | Capability focus |
|---|---|---|
| MVP validation | Dependable local archive | CAP-01/02 foundations, CAP-03/04 baseline, CAP-07 normalized export, CAP-09 local storage, CAP-10 privacy baseline |
| V1 productization | Usable local product | CAP-03/04 UX, CAP-12, diagnostics, attachment handling, stronger backup/restore |
| Provider expansion | Broader source coverage | CAP-01 adapters, CAP-07 formats, CAP-23 where official APIs exist |
| Personal knowledge | Traceable knowledge | CAP-05, CAP-06, CAP-24 |
| Integrations | Authorized context reuse | CAP-08, CAP-21 |
| Storage ecosystem | User-selected storage | CAP-09, CAP-17/18 |
| Trust and extension ecosystem | Verifiable and extensible project | CAP-11, CAP-13, CAP-22 |

This table does not override Product Definition, release gates, or accepted ADRs. CAP numbering is a stable catalog identifier, not delivery sequence.

## 6. Cross-cutting acceptance requirements

Every capability promoted to implementation must define user problem and outcome; scope/non-goals; status, priority, target horizon, and dependencies; acceptance criteria and failure cases; privacy/security data-flow impact; provenance and data-loss behavior; schema/archive compatibility and migration impact; operational cost; tests/documentation/release evidence; and rollback, deletion, and recovery behavior where applicable.

Security, legal, provider-terms, and privacy blockers override scoring or schedule pressure.

## 7. Idea intake and lifecycle

GitHub Issues are the canonical proposal record. Use **idea** for raw untriaged submissions. After triage, add **VISION** when the proposal affects strategic direction, or **CAPABILITY** when it describes a product/system capability. Add existing type, area, priority, and stage labels as needed.

Suggested lifecycle: Submitted → Triage → Research / Needs design → Accepted / Backlog → Ready → In progress → In review → Done. Alternative outcomes: Deferred, Declined, Duplicate. Use the GitHub Project Status field rather than duplicating workflow state in labels. Accepted does not mean scheduled; Ready means scope, dependencies, and acceptance criteria are understood.

A proposal should capture, where known: problem, user/scenario, desired outcome, evidence, alternatives, scope, acceptance criteria, affected areas, data/privacy implications, compatibility/migration, effort/dependencies, and proposer interest. Partial submissions are acceptable.

## 8. Evaluation framework

Score candidates from 1 (low) to 5 (high), using judgment alongside the score:

| Dimension | Weight |
|---|---:|
| User value and pain severity | 20% |
| Strategic fit | 15% |
| Evidence/demand | 15% |
| Feasibility and reliability | 15% |
| Privacy and security posture | 15% |
| Development and operational cost | 10% |
| Ecosystem leverage | 5% |
| Reversibility/future flexibility | 5% |

Legal restrictions, unsafe data handling, unbounded operational costs, and conflicts with MVP boundaries can block a proposal regardless of score.

## 9. SEO and discoverability scope

Address real search intent around managing ChatGPT exports, searching AI conversation history, preserving branches and attachments, provider-independent archives, local-first privacy, and AI data portability. Publish focused pages only when they explain a real, supported workflow. Clearly distinguish current support from proposals; do not imply provider affiliation or claim unsupported compatibility.

Suggested topics: ChatGPT export manager/viewer, search ChatGPT history, parse conversations.json, preserve attachments and branches, multi-provider AI archive, local-first conversation manager, portable AI knowledge, developer adapters, and privacy-aware context retrieval.

## 10. Risks and open research

- Strongest target segment and willingness to pay.
- Real-export fidelity across providers and export generations.
- Retention defaults and privacy-scanner quality.
- Client-side encryption, key loss, metadata/index leakage, and recovery.
- OAuth scope, provider API coverage, and terms.
- Cloud storage semantics, multi-device conflict handling, and cost.
- Retrieval accuracy, stale code, and provenance in developer knowledge.
- MCP/tool permission boundaries and prompt-injection risks.
- Legal/licensing implications of contributions and marketplace models.
- Whether open-source trust claims can be backed by reproducible builds and release attestations.

## 11. Maintenance and authority

- **VISION.md** owns strategic direction and principles.
- This **CAPABILITY.md** owns capability definitions, status, and dependencies.
- **Product-Definition.md** owns current MVP scope.
- ADRs own accepted technical decisions.
- GitHub Issues/Project own proposal workflow and execution tracking.
- Changelog/releases own shipped behavior.

Update the catalog when a capability is added, split, promoted, deferred, rejected, implemented, or validated. Record date and rationale for material status changes. Never rewrite a proposal as if it had always been committed.

## 12. Related documents

- [Product Vision](VISION.md)
- [Product Definition](Product-Definition.md)
- [Release Boundaries](Release-Boundaries.md)
- [Project Governance](../PROJECT-GOVERNANCE.md)
- [System Architecture](../architecture/System-Architecture.md)
- [Canonical Data Model](../architecture/Canonical-Data-Model.md)
- [Import/Export Architecture](../architecture/Import-Export-Architecture.md)
- [Interoperability Architecture](../architecture/Interoperability-Architecture.md)
- [MVP Roadmap](../development/MVP-Roadmap.md)
- [ChatGPT Export Forensics](../CHATGPT-EXPORT-FORMAT-FORENSICS.md)

---

A capability entry is not a release promise. Product Definition and accepted ADRs remain authoritative.
