# Rellune — Product Vision, Capability Catalog, Storage Strategy, and Community Roadmap

**Document type:** Product vision and living capability register  
**Status:** Proposed long-term product blueprint; not a scope change  
**Version:** 1.0.0  
**Prepared:** 2026-12-19  
**Repository:** [totalbrain/rellune](https://github.com/totalbrain/rellune)  
**Current product state:** Alpha technical preview; real-export MVP validation remains open

> Rellune is a provider-independent, privacy-aware system for preserving, organizing, searching, understanding, and transferring AI conversation histories and the knowledge accumulated through them. It aims to turn fragmented, provider-locked chat logs into durable, user-controlled information assets.

This is a **living product vision and capability catalog**. It records the current documented baseline, the broader product direction, candidate capabilities, open research areas, and the process by which the community can propose and track new ideas. Inclusion in this document does not mean a feature is implemented, approved, funded, or committed to a release.

---

## 1. Executive summary

AI conversations increasingly contain valuable work: software designs, decisions, research, learning notes, creative work, personal context, generated files, and long-running project history. Yet this material is fragmented across AI providers, interfaces, accounts, export formats, and storage systems.

Rellune aims to give people control over that accumulated work.

The product vision has five connected pillars:

1. **Import and preserve:** collect user-authorized exports from AI providers, parse their structures, and preserve both normalized and provider-specific evidence.
2. **Organize and retrieve:** browse, filter, tag, group, and search conversations and their artifacts across providers.
3. **Understand and consolidate:** derive summaries, topics, entities, decisions, relationships, and reusable knowledge while retaining traceability to original messages.
4. **Transfer and connect:** export portable archives and selectively provide authorized context to other AI assistants, agents, and applications.
5. **Own the infrastructure:** support local-first use and, over time, user-selected cloud databases and S3-compatible object storage without binding the product to one cloud vendor.

The product should evolve from a reliable archive manager into personal AI interaction and knowledge infrastructure. It should not attempt to become an all-purpose AI chat client before the archive problem is solved and validated.

## 2. Naming, attribution, and terminology

- **Rellune** is the current repository and project/product working name.
- **Chatbus** is an earlier product concept/name used in project discussions and historical notes. Search content may refer to both names during the transition.
- The final commercial product naming and trademark strategy remain open.
- “AI conversation archive”, “ChatGPT export manager”, and “AI data portability” describe product categories and search intents; they are not claims of affiliation with OpenAI or other providers.

Use “Rellune” for current repository documentation unless a future naming decision explicitly changes it.

## 3. Evidence and decision labels

Every capability in this catalog must be interpreted using these labels.

| Label | Meaning |
|---|---|
| **IMPLEMENTED — ALPHA** | Present in the current repository or alpha preview; not necessarily validated against real exports. |
| **DOCUMENTED BASELINE** | Explicitly included in current product/architecture documents. |
| **AGREED DIRECTION** | Repeatedly discussed as a product goal, but not necessarily scoped or approved for a release. |
| **PROPOSED** | A candidate idea recorded for evaluation; not a commitment. |
| **RESEARCH NEEDED** | Depends on provider behavior, standards, security, legal, cost, or user-demand research. |
| **DEFERRED** | Intentionally outside the current MVP boundary. |
| **REJECTED** | Considered and declined; retain rationale to avoid repeatedly reopening it without new evidence. |

The labels describe product status, not technical quality. A proposal may later be accepted, deferred, split, or rejected.

## 4. Current verified baseline — what exists today

The repository is more advanced than an initial planning-only project, but it is not yet a validated MVP.

### 4.1 Implemented alpha capabilities

According to the repository README, Stage 7 checklist, and project status snapshot:

- Python local runtime and CLI.
- Provider-isolated ChatGPT and Grok adapter implementations.
- Provider-neutral reference/virtual adapter for development tests.
- Canonical import pipeline with validation, provenance, source identifiers, extensions, and mapping warnings.
- Input fingerprinting and import-run identity.
- Incremental/batched processing foundations.
- Duplicate-safe conversation import behavior.
- SQLite canonical persistence and schema migrations.
- SQLite FTS5 full-text search projection with rebuild support.
- Conversation browse/search and lifecycle-aware result resolution.
- Account-scoped project and tag organization with many-to-many links.
- Versioned provider-independent archive export (format 1.0) with a loss report.
- Delete, backup, restore, and opt-in managed raw-source retention foundations.
- Synthetic fixtures, automated tests, CI, release automation, GitHub issue templates, and project governance.

These are alpha implementation claims, not evidence that every provider export edge case is supported.

### 4.2 Current MVP validation gap

The MVP readiness gate remains open until representative sanitized ChatGPT and Grok exports pass the real-export validation process. In particular, real data must be checked for:

- conversation/message counts and identities;
- timestamps, roles, branches, and message ordering;
- content parts, tool metadata, attachments, and artifacts;
- missing or unresolved references;
- repeat import and duplicate behavior;
- search, browse, export, rebuild, migration, backup/restore, deletion, and retention;
- explicit warnings and documented limitations.

Synthetic tests do not replace this evidence gate.

### 4.3 Current technology decision

The accepted MVP runtime decision is local-first Python with SQLite as the authoritative canonical store and SQLite FTS5 as a rebuildable search projection. Raw source and artifacts are retained only under an explicit policy. No hosted database, cloud object store, public API, MCP, A2A, or network listener is required for the MVP.

See:
- [Product Definition](Product-Definition.md)
- [System Architecture](../architecture/System-Architecture.md)
- [Canonical Data Model](../architecture/Canonical-Data-Model.md)
- [Stage 5 — Technology and Runtime Architecture](../development/Stage-5-Technology-and-Runtime-Architecture.md)
- [Project Status](../development/PROJECT-STATUS.md)
- [Stage 7 Release Checklist](../development/Stage-7-Release-Checklist.md)

---

## 5. Product problem and user value

### 5.1 Problems to solve

1. **Fragmented histories:** users interact with several AI providers, each with a separate archive and interface.
2. **Poor retrieval at scale:** finding a particular answer, code sample, decision, or explanation becomes harder as histories grow.
3. **Provider lock-in:** users cannot reliably carry their conversation history and accumulated context to another provider.
4. **Loss of structure:** exports may contain branches, tool calls, attachments, metadata, and relationships that a plain-text transcript loses.
5. **Knowledge decay:** valuable conclusions remain buried in old conversations and are not consolidated into reusable knowledge.
6. **Export opacity:** provider export formats can be large, undocumented, inconsistent, and difficult to inspect.
7. **Storage dependence:** users may want local control, their own cloud bucket, or a hosted service without surrendering portability.
8. **Repeated context work:** users repeatedly explain projects, preferences, decisions, and technical constraints to different assistants.
9. **Weak ecosystem extensibility:** developers need stable contracts, adapters, APIs, and contribution workflows to extend provider coverage and integrations.

### 5.2 Primary user groups (hypotheses)

- Individuals with large ChatGPT or multi-provider histories.
- Software developers and technical professionals who use AI conversations as working notes.
- Researchers, students, writers, and knowledge workers with long-running projects.
- Privacy-conscious and local-first users.
- AI power users who migrate between providers or models.
- Developers building importers, search tools, agents, and AI productivity integrations.
- Teams and organizations that need governed retention and retrieval of AI-assisted work.

These segments are hypotheses. Usage interviews, retention, activation, and willingness-to-pay evidence must determine which segment is the initial commercial focus.

## 6. Capability catalog

The following catalog is intentionally broad. It captures the current foundation and the long-term possibilities without expanding the MVP automatically.

### 6.1 Import, ingestion, and export-format intelligence

**Goal:** make user-authorized AI data exports understandable, repeatable, and loss-aware.

Candidate capabilities:

- Import ZIP, JSON, HTML, Markdown, CSV, and other provider-supported export containers where evidence supports them.
- Detect provider, export generation, file layout, shards, manifests, and format variants.
- Provider adapters for ChatGPT and Grok initially; Claude, Gemini, and other systems later.
- Import from official APIs or connectors only where officially supported and permitted.
- Parse conversation lists, mapping graphs, messages, branches, current/active paths, sessions, and metadata.
- Preserve message role, channel, recipient, model, timestamps, status, feedback, and provider IDs where available.
- Preserve content parts in order, including text, code, images, files, links, audio/video references, structured payloads, and unknown parts.
- Preserve tool calls, tool results, browsing/code/file-search metadata, and other structured interactions where present.
- Associate attachments and generated artifacts with their messages and conversations.
- Reconcile file manifests, library metadata, opaque asset pointers, and physical files.
- Detect missing assets, broken references, duplicate files, orphan nodes, malformed records, and unsupported types.
- Produce import previews, dry runs, progress summaries, warning reports, and actionable error details.
- Support incremental and bounded-memory processing of large archives.
- Support safe retries, resumability where feasible, transactional rollback, and idempotent re-import.
- Keep provider-specific parsing outside the canonical domain model.
- Preserve raw source evidence or source references under explicit retention controls.
- Generate provider-format compatibility reports and regression fixtures.
- Detect schema drift between export generations without assuming undocumented schemas are stable.
- Support selective import by account, provider, project, date, or conversation where source structure permits.
- Compare two exports from the same account to identify additions, removals, or changed records.

**Current evidence:** ChatGPT/Grok adapters and importer pipeline exist in alpha; real-export validation remains a release gate. The ChatGPT forensics document records observed structures and unresolved edge cases. It is not an official provider schema contract.

### 6.2 Canonical data model and preservation

**Goal:** establish a provider-independent, versioned representation without erasing source-specific information.

Core and candidate domain concepts:

- User and local account.
- Provider and provider account/source identity.
- Workspace, project, collection, and folder.
- Conversation and session.
- Message, role, channel, and content part.
- Branch, parent/child edge, active path, and alternate response.
- Attachment, file, generated artifact, and asset reference.
- Tool call, tool result, and external resource reference.
- Import run, source archive, source record, and provenance.
- Tags, annotations, bookmarks, notes, and feedback.
- Conversation/message relationships and cross-references.
- User preferences and explicitly user-provided context.
- Derived summary, topic, entity, decision, and knowledge record.
- Schema version, archive format version, migration record, and history.
- Extension namespaces for provider-specific or future fields.

Preservation principles:

- Keep canonical semantics separate from provider-native structures.
- Preserve raw/unmapped fields or a traceable source reference where policy allows.
- Keep source identity distinct from local identity.
- Preserve timestamp precision and distinguish source time from import time.
- Do not flatten branches or multimodal content silently.
- Make all transformations traceable and report unavoidable information loss.
- Treat derived knowledge as rebuildable and never as a replacement for source records.
- Version canonical schema and archive format independently.
- Define migration and compatibility policies before breaking changes.

**Current evidence:** the canonical model document specifies the MVP semantic contract and provenance requirements. Physical storage uses SQLite for the current local runtime.

### 6.3 Archive management and organization

**Goal:** make large archives navigable and useful.

Candidate capabilities:

- Browse conversations by provider, project, date, title, role, and content type.
- Filter by date range, model, provider, branch, attachment presence, and import run.
- Create, rename, merge, and delete projects and tags.
- Many-to-many project and tag assignment.
- Collections, folders, saved views, and smart filters.
- Pin, bookmark, favorite, archive, and soft-delete conversations.
- Add private notes and annotations to conversations or individual messages.
- Link related conversations and projects.
- View conversation timelines and branch trees.
- Inspect source metadata, import warnings, and provenance.
- Preview supported files and generated artifacts.
- Detect near-duplicate conversations or repeated imports.
- Bulk-select and organize/export/delete selected records.
- Provide accessible keyboard navigation and a low-friction interface.
- Support multiple local archives and explicit account selection in a later product surface.

**Current evidence:** browse/search, project/tag organization, and lifecycle-aware records exist in the alpha runtime. Rich UI, collections, annotations, saved views, and advanced bulk workflows are proposals unless separately implemented.

### 6.4 Search and retrieval

**Goal:** retrieve exact information across providers and, later, across derived knowledge.

Candidate capability ladder:

1. Full-text search over conversation titles and message text.
2. Filters for provider, date, project, tag, role, model, and artifact presence.
3. Search-result snippets, matched-message navigation, and highlighting.
4. Search within a conversation or project.
5. Search across supported attachment text and extracted transcripts.
6. Search syntax, saved queries, and query history.
7. Semantic/vector search using optional embeddings.
8. Hybrid retrieval combining lexical and semantic ranking.
9. Similar-conversation and related-topic discovery.
10. Natural-language questions over a selected archive with citations to source messages.
11. Cross-provider retrieval and context assembly.
12. Relevance feedback and user-controlled ranking.

Search must enforce archive/account scope and lifecycle state before returning results. Search indexes are derived projections; canonical records remain authoritative. Embeddings and extracted text must be deletable and rebuildable according to retention policy.

### 6.5 Knowledge extraction and personal knowledge management

**Goal:** convert repeated conversations into useful, traceable knowledge without inventing facts or hiding uncertainty.

Candidate capabilities:

- Conversation summaries and project-level summaries.
- Topic and tag suggestions.
- Entity extraction and entity disambiguation.
- Relationship extraction between people, technologies, projects, concepts, and documents.
- Decision detection: decision, rationale, alternatives, owner, date, and source messages.
- Open-question, task, and unresolved-issue extraction.
- Code snippet and reusable solution indexing.
- Timeline of project decisions and evolving assumptions.
- Detection of repeated questions, recurring themes, and contradictory statements.
- Knowledge graph projections and graph exploration.
- Personal knowledge base built from conversations and user-approved sources.
- Source-linked notes and citations down to message/content-part level.
- Confidence, extraction method, model, timestamp, and provenance on derived records.
- Human review, correction, merge, and deletion of extracted knowledge.
- Recompute derived knowledge after source changes or model changes.
- Export selected knowledge as Markdown, JSON, or context packages.

**Guardrail:** summaries, inferred preferences, and extracted facts are derived data. They must be labeled as such, linked to evidence, reviewable, and removable. They must never silently rewrite the original conversation.

**MVP status:** deferred. The MVP should first establish reliable source preservation and search.

### 6.6 Memory and cross-provider context continuity

**Goal:** help users reuse relevant context across AI providers without creating uncontrolled synchronization.

Candidate capabilities:

- User-controlled profile/context documents.
- Project-specific context packs.
- Reusable instructions and preference sets.
- Explicitly approved memory items with provenance and expiration/review controls.
- Generate a context bundle for a chosen provider or task.
- Copy/export context in provider-neutral Markdown/JSON.
- Compare provider memory or instruction exports where available.
- Context versioning and change history.
- Context injection into supported AI clients through integrations.
- Selective synchronization with explicit source-of-truth and conflict rules.
- Detect stale or contradictory context.
- Exclude sensitive projects or conversations from context sharing.

This capability requires careful separation between archived conversation facts, user-authored preferences, inferred profile data, and provider-specific memory. Automatic bidirectional sync is a future research area, not an MVP assumption.

### 6.7 Portable archive and interoperability

**Goal:** let users move their data and selected knowledge between tools.

Candidate capabilities:

- Versioned provider-independent archive format.
- Deterministic export and re-import.
- Export by provider, project, tag, date range, conversation, or selected messages.
- Export to JSON, Markdown, HTML, CSV, and archive bundles where semantics can be represented.
- Export provenance, branches, relationships, attachments, and loss reports.
- Provider-compatible export only where the destination provider supports a documented/importable format.
- Round-trip tests and compatibility matrix.
- Portable manifest, checksums, and integrity verification.
- Context packages for external assistants.
- Import/export command-line interface and future SDK.
- Clear report of unsupported or non-transferable provider data.

Rellune must not claim that a normalized archive can be imported natively into every provider. Provider-native round trips require evidence and dedicated adapters.

### 6.8 Integrations, APIs, tools, and agents

**Goal:** make Rellune extensible without coupling its core to one protocol.

Candidate integration layers:

- Stable in-process application services.
- Local command-line interface.
- Optional local HTTP API and OpenAPI contract when there is a validated use case.
- MCP Server to expose user-authorized search and retrieval to external AI clients.
- MCP Client if Rellune later needs to consume external MCP tools/resources.
- A2A only if Rellune becomes an agent or needs agent-to-agent delegation.
- Reusable Agent Skills for repeatable archive workflows.
- Provider adapters and importer SDK.
- Plugin/extension interfaces for parsers, exporters, search providers, and enrichment processors.
- Webhooks/events for future integrations.
- Browser or desktop integrations only after security and demand validation.
- Automation connectors for backups, exports, and approved workflows.

Protocol adapters must call application services, not access SQLite tables directly. MCP, A2A, OpenAPI, OAuth/OIDC, and other standards solve different problems and must remain optional integration boundaries.

**Current status:** MCP, A2A, public API, and remote integrations are explicitly outside the MVP.

### 6.9 Storage, cloud, backup, and portability

**Goal:** preserve local-first ownership while allowing users to choose where structured records and files live.

The long-term storage design should separate at least three concerns:

1. **Canonical structured database:** accounts, conversations, messages, relationships, metadata, projects, tags, import runs, and provenance.
2. **Object/file storage:** raw export bundles (if retained), attachments, generated artifacts, large binary content, and backup objects.
3. **Derived indexes:** full-text indexes, embeddings, previews, extracted text, caches, and other rebuildable data.

These are different workloads and should not be forced into one storage technology.

#### 6.9.1 Storage deployment modes (proposals)

| Mode | Description | Likely audience | Status |
|---|---|---|---|
| Local-only | SQLite plus managed local files; no required network service | Privacy-conscious individuals and MVP users | **MVP baseline** |
| User-owned cloud backup | Local canonical database with encrypted backups and/or object copies in a bucket selected by the user | Users who want off-device resilience | **PROPOSED** |
| User-owned S3-compatible storage | Attach an S3-compatible bucket for artifacts, retained source files, and backup bundles | Technical users and self-hosters | **PROPOSED** |
| Hosted database + object storage | Managed relational database and object storage operated by Rellune or a hosting partner | Users who need multi-device access | **FUTURE / RESEARCH** |
| Self-hosted server | User operates Rellune services and chooses database/object-storage providers | Teams, privacy-conscious organizations | **FUTURE / RESEARCH** |
| Hybrid sync | Local cache plus remote authoritative or replicated data with offline behavior | Multi-device users | **FUTURE / HIGH COMPLEXITY** |

#### 6.9.2 S3-compatible object storage

S3-compatible storage is a strong candidate for the **object storage interface**, not a replacement for the canonical relational database.

Potential targets may include Amazon S3 and compatible services such as Cloudflare R2, Backblaze B2 S3-compatible API, Wasabi, and self-hosted MinIO. Listing a provider does not mean it is tested, certified, endorsed, or committed for support.

A future storage adapter should define a narrow capability contract around:

- bucket/container and object key;
- upload/download and multipart upload where required;
- metadata and content type;
- checksums and integrity verification;
- object versioning where supported;
- lifecycle/retention operations;
- encryption and server-side encryption capabilities;
- access policy and credential handling;
- pre-signed URLs only when safe and necessary;
- pagination/listing and deletion;
- retry, timeout, and resumable transfer behavior.

**S3 compatibility is not perfect portability.** Providers can differ in IAM, encryption, object-lock, lifecycle rules, multipart limits, consistency behavior, versioning, API edge cases, egress costs, and operational tooling. Rellune should publish a capability matrix and test each supported provider rather than promise that every “S3-compatible” service behaves identically.

#### 6.9.3 Database strategy

- SQLite remains the correct MVP choice for a single-user local archive.
- PostgreSQL is a candidate for a future hosted or multi-user deployment, subject to tenancy, concurrency, backup, encryption, and cost requirements.
- A cloud database is not the same thing as object storage.
- S3-compatible buckets should store binary objects and backup bundles, not be treated as a relational database.
- A storage/repository abstraction may support future database implementations, but premature generic abstractions should not make the MVP harder to build.
- The canonical archive format must remain portable even if the physical database changes.

#### 6.9.4 Backup, sync, and recovery

Candidate capabilities:

- One-click local backup and restore.
- Scheduled backups.
- Encrypted backup bundles.
- User-selected backup destination.
- S3-compatible backup target.
- Retention/rotation policies.
- Integrity checks and restore verification.
- Point-in-time recovery where the chosen backend supports it.
- Cross-device sync with conflict detection.
- Offline-first operation and deferred upload.
- Clear deletion propagation and remote object cleanup.
- Storage usage, transfer, and egress visibility.

**Important design warning:** file sync is not database replication. Copying a live SQLite database into a bucket is not a safe general-purpose synchronization protocol. A future remote design needs snapshots, transactional export, a change log, or a database service designed for concurrent access. Conflict resolution, encryption-key ownership, deletion semantics, and restore behavior must be designed explicitly.

#### 6.9.5 Privacy and security requirements

- Local-only mode must remain available.
- Remote storage must be opt-in and explain exactly which data leaves the device.
- Encrypt data in transit and at rest; evaluate client-side encryption for user-owned buckets.
- Keep credentials outside repository files and logs.
- Prefer short-lived credentials and least privilege.
- Separate bucket/object access from application authorization.
- Support revocation, key rotation, deletion, and retention policies.
- Never send conversation content to third-party AI services without explicit user action/consent.
- Document provider retention, location, and subprocessors for hosted options.
- Test backup restore and deletion, not merely upload success.

### 6.10 Privacy, security, and governance

Candidate capabilities and non-functional requirements:

- Private by default.
- Local-first baseline and explicit remote opt-in.
- Clear data ownership and export rights.
- Data minimization and configurable raw-source retention.
- Encryption in transit and at rest for remote modes.
- Tenant and account isolation if hosted mode is introduced.
- Authentication and fine-grained authorization.
- Audit trails for access, export, deletion, and external integrations.
- User-controlled retention and deletion, including derived indexes and remote objects.
- Secret/token redaction in logs and issue reports.
- Safe handling of untrusted imported content and prompt-injection strings.
- Input size limits, path traversal protection, malware-scanning strategy where appropriate, and archive-bomb defenses.
- Threat modeling for local MCP, remote APIs, and third-party integrations.
- Privacy impact assessment and legal review before commercial hosted processing.
- Clear distinction between source records, user-authored data, and AI-derived data.

### 6.11 Developer platform and extension ecosystem

**Goal:** allow external developers and contributors to expand provider coverage and ecosystem utility.

Candidate capabilities:

- Documented adapter contract and SDK.
- Provider capability matrix.
- Canonical schema and archive-format documentation.
- Test fixture conventions and sanitized sample packs.
- Importer/exporter plugin interfaces.
- Search/enrichment extension interfaces.
- Plugin manifest, version compatibility, permissions, and signing strategy.
- Example adapters and starter templates.
- Conformance tests and compatibility certification.
- Public roadmap and issue tracking.
- Contributor documentation and good-first-issue labels.
- Release notes and contributor credits.
- Optional developer API and integration examples.
- Community discussions and proposal process.

Extensions must be sandboxed or permission-scoped where they process private data. A plugin must not receive the whole archive by default.

### 6.12 User experience and accessibility

Candidate capabilities:

- Minimal import wizard with clear progress and warnings.
- Local archive selection and management.
- Search-first home screen.
- Conversation and branch viewer.
- Artifact preview and download.
- Project/tag navigation.
- Import history and diagnostics.
- Backup/restore workflow.
- Export selection and loss report.
- Data-retention and privacy controls.
- Keyboard accessibility and screen-reader semantics.
- Responsive desktop and web interfaces.
- Localization and right-to-left support, including Persian.
- Clear novice mode and advanced diagnostics mode.

The exact UI framework and desktop/web packaging remain separate decisions.

### 6.13 Commercial and ecosystem hypotheses

Potential models to validate, not commitments:

- Free local archive with paid convenience features.
- Paid hosted sync and managed storage.
- Subscription for advanced semantic search and knowledge workflows.
- Team/organization plans with access control and retention policies.
- Paid API or higher-volume integration tiers.
- Enterprise/self-hosted support.
- Marketplace or revenue-sharing for third-party extensions, if demand and governance justify it.

Do not charge users for basic access to their own archive or make export hostage to a subscription. Avoid monetization that conflicts with privacy, user ownership, or trust.

---

## 7. Roadmap: MVP, V1, and future

This table is a planning hypothesis. The current Product Definition and accepted ADRs remain authoritative for release scope.

| Horizon | Primary outcome | Candidate capabilities |
|---|---|---|
| **MVP — validate the archive** | A dependable local archive for initial providers | Real ChatGPT/Grok validation; robust import; canonical preservation; SQLite/FTS5; browse/filter; projects/tags; normalized export; deletion; backup/restore; privacy documentation |
| **V1 — usable product surface** | A product ordinary users can install and operate | Minimal UI; smoother import/export; multiple local archives; stronger diagnostics; provider capability matrix; improved attachment handling; documented SDK/CLI; optional encrypted user-controlled backup experiments |
| **V1.x — broaden coverage** | More providers and more useful retrieval | Claude/Gemini adapters; more export formats; richer filtering; attachment text indexing; larger archive benchmarks; improved portability |
| **Future — personal knowledge** | Turn archive into traceable knowledge | Summaries, topic/entity extraction, decisions, semantic/hybrid search, knowledge graph projections, context packs, user-approved memory |
| **Future — integrations** | Reuse authorized archive context elsewhere | Local/remote API, MCP Server, optional OAuth/OIDC, Agent Skills, later MCP Client/A2A if justified |
| **Future — storage ecosystem** | User choice across local and cloud infrastructure | S3-compatible object storage, encrypted cloud backups, hosted PostgreSQL, self-hosting, multi-device sync |
| **Future — platform** | Extensible ecosystem and organizational use | Plugin SDK, adapter registry, team controls, audit, enterprise/self-hosted deployment, developer platform |

### 7.1 MVP must not silently expand

The current MVP does not include automatic knowledge graphs, semantic search, AI memory synchronization, cross-provider context injection, public developer APIs, MCP, A2A, hosted multi-tenancy, or cloud object storage. Those remain follow-on proposals unless an explicit product decision and ADR change the boundary.

### 7.2 Release gates

A feature is not “done” merely because code exists. Completion should include:

- documented user problem and scope;
- acceptance criteria;
- tests and failure cases;
- privacy/security impact review;
- migration and compatibility impact;
- documentation and changelog updates;
- issue/project status update;
- CI and review;
- release evidence where relevant.

---

## 8. Idea intake and community proposal system

Rellune should make idea submission easy while ensuring that the roadmap remains evidence-driven. GitHub Issues are the default traceable intake channel; GitHub Discussions, community conversations, and external feedback may be converted into issues after consent and triage.

### 8.1 Submission channels

1. **GitHub Issue with the `idea` label:** preferred path for a concrete feature or product idea.
2. **GitHub Discussions:** suitable for open-ended questions, early exploration, and community debate.
3. **Pull request:** suitable for a concrete implementation; link it to an accepted issue.
4. **External channels:** feedback from forums, email, social platforms, or user interviews should be summarized into a GitHub issue, with personal data removed and attribution included only with permission.
5. **Private security channel:** vulnerabilities and sensitive data must never be filed as public ideas/issues.

A proposal should be searchable and linkable from the repository. Do not rely on an untracked chat message as the sole record of an accepted feature.

### 8.2 Required labels

The existing repository already uses labels such as `type:feature`, `type:bug`, `type:task`, `type:docs`, `type:security`, `priority:P0-P3`, `stage:*`, `good first issue`, `help wanted`, and `needs decision`.

Recommended additions:

- `idea` — raw product or technical proposal awaiting triage.
- `idea:research` — needs evidence, prototype, or user validation.
- `idea:accepted` — accepted into the candidate backlog, not necessarily scheduled.
- `idea:declined` — reviewed and declined; rationale recorded.
- `idea:duplicate` — duplicate of an existing proposal.
- `idea:needs-design` — requires product/architecture design.
- `area:storage`, `area:integrations`, `area:knowledge`, `area:developer-ecosystem`, `area:ux` — add only where the existing taxonomy does not already cover the area.

The `idea` label is an intake classification, not a promise of implementation.

### 8.3 Idea lifecycle

Use the GitHub Project status field for workflow state and labels for classification. Avoid duplicating the same status in several places.

| State | Meaning | Exit condition |
|---|---|---|
| **Submitted** | Idea received and recorded | Initial triage |
| **Triage** | Check clarity, scope, duplicates, safety, and product relevance | Research, design, accepted, duplicate, or declined |
| **Research** | Gather user evidence, technical feasibility, cost, and risks | Evidence summary and recommendation |
| **Needs design** | Accepted problem but solution is not sufficiently defined | Design proposal and acceptance criteria |
| **Accepted / Backlog** | Worth pursuing; not yet scheduled | Prioritized and moved to Ready |
| **Ready** | Scoped, dependencies understood, acceptance criteria defined | Implementation starts |
| **In progress** | Active implementation | PR opened |
| **In review** | Code/design review and CI | Merge or changes requested |
| **Done** | Merged, tested, documented, and released or explicitly assigned to a release | Close with outcome |
| **Deferred** | Valid idea, but not a current priority | Revisit date or trigger recorded |
| **Declined** | Not a fit or insufficient value; rationale documented | Close |
| **Duplicate** | Existing issue tracks the same problem | Link canonical issue and close |

### 8.4 Suggested idea issue content

Every proposal should answer, as far as known:

- **Problem:** what user problem or unmet need exists?
- **User and scenario:** who experiences it, and when?
- **Proposed outcome:** what should become possible?
- **Evidence:** user requests, examples, workflow observation, data, or links.
- **Alternatives:** current workaround and other possible solutions.
- **Scope:** what is included and explicitly excluded?
- **Acceptance criteria:** how would we know it works?
- **Affected areas:** import, canonical model, search, storage, privacy, API, UX, etc.
- **Data/privacy:** what user data is read, retained, transmitted, or derived?
- **Compatibility/migration:** schema, archive, provider, or storage implications.
- **Effort and dependencies:** rough estimate, uncertainty, external requirements.
- **Contributor interest:** whether the proposer wants to research, design, or implement it.

Partial submissions are acceptable. Maintainers should help refine promising ideas rather than rejecting them solely for incomplete templates.

### 8.5 Evaluation framework

Score candidate ideas from 1 (low) to 5 (high). A score supports discussion; it does not replace judgment.

| Dimension | Weight | Evaluation question |
|---|---:|---|
| User value and pain severity | 20% | Does this solve a frequent, costly, or important user problem? |
| Strategic fit | 15% | Does it advance user-owned AI data and knowledge portability? |
| Evidence / demand | 15% | Is there real user evidence rather than technical enthusiasm alone? |
| Feasibility and reliability | 15% | Can it be built and maintained safely with available resources? |
| Privacy and security posture | 15% | Can it meet the product's privacy expectations? A serious unresolved risk is a blocker. |
| Development and operational cost | 10% | Is the effort and ongoing cost justified? |
| Ecosystem leverage | 5% | Does it enable users, providers, or contributors beyond one narrow case? |
| Reversibility / future flexibility | 5% | Does it preserve portability and avoid unnecessary lock-in? |

A weighted score can help rank ideas, but **hard constraints override the score**: legal restrictions, unsafe data handling, unbounded operational costs, or a conflict with the MVP boundary may block acceptance.

Suggested decisions:
- **Explore:** promising but evidence is weak.
- **Prototype:** uncertainty can be reduced with a small experiment.
- **Accept:** clear value and a feasible scope.
- **Defer:** valuable but mistimed or too costly.
- **Decline:** poor fit, low value, unacceptable risk, or unsupported assumption.

### 8.6 Tracking and transparency

For each accepted idea, maintain:

- canonical issue URL and stable issue number;
- proposer and attribution preference;
- current status and priority;
- product area and target horizon (MVP/V1/Future);
- decision summary and rationale;
- research links and evidence;
- dependencies and related issues/ADRs;
- implementation PRs and commits;
- release/version in which it shipped;
- contributor credits and outcome.

The public Project board should remain the source of truth for planned work. The roadmap is a curated view, not a second issue tracker.

### 8.7 Community feedback loop

- Publish a roadmap with explicit “planned”, “exploring”, and “not committed” distinctions.
- Invite users to comment, vote, and add use cases.
- Periodically review high-interest ideas and report decisions.
- Close the loop with a short explanation when an idea is accepted, deferred, or declined.
- Convert recurring feedback into product research rather than treating raw reaction counts as proof of demand.
- Avoid promising dates until scope, dependencies, and capacity are known.

---

## 9. Contributor recognition, credit, and participation

Rellune should make meaningful contributions visible and encourage developers to participate.

### 9.1 Recognition mechanisms

- Preserve Git commit and Pull Request authorship.
- Credit design, research, documentation, testing, bug reports, and community support—not only code.
- Include contributors in release notes and a maintained contributors page.
- Link accepted ideas to their proposer where attribution is requested.
- Offer opt-in public profiles and preferred display names.
- Maintain a contribution guide and good-first-issue/help-wanted labels.
- Consider a `CITATION.cff` file and archival DOI for stable research/software releases.
- Record substantial design decisions and their authors in ADR history.
- Provide clear maintainership and review pathways for repeat contributors.

### 9.2 Credit is not ownership or compensation

Public credit does not automatically grant equity, employment, revenue share, exclusive rights, or guaranteed implementation. Any paid bounty, sponsorship, grant, or revenue-sharing program must have separate written terms, eligibility rules, funding, tax/legal review, and explicit acceptance by participants.

### 9.3 Idea attribution and intellectual property

A public issue creates a dated, traceable record of a proposal and its discussion, but it does not by itself establish exclusive ownership of an abstract idea or guarantee legal protection.

The repository currently uses the MIT License. MIT is permissive: it allows reuse, modification, distribution, and commercial use subject to its notice conditions. Therefore:

- Preserve the repository's license and copyright notices.
- Do not describe the public idea catalog as exclusive or legally protected merely because it is published here.
- Decide deliberately whether MIT remains suitable as the project grows.
- Consider a trademark strategy for the Rellune name/logo separately from copyright in code and documentation.
- Consider contributor licensing terms (DCO or CLA) before accepting substantial external contributions if legal review recommends them.
- Obtain consent before publishing a person's name, employer, private feedback, or non-public proposal.
- Do not copy third-party proprietary material into issues or docs without permission.

A dated repository history, signed releases, and archived versions help establish provenance and credit. They are not substitutes for legal advice or formal IP registration.

---

## 10. SEO and discoverability strategy

This document is intentionally structured to answer search intent around managing ChatGPT exports and preserving AI conversation histories. SEO should be useful and technically accurate, not keyword stuffing or misleading provider affiliation.

### 10.1 Primary search intents

- Manage ChatGPT export data.
- ChatGPT export manager.
- ChatGPT data export viewer.
- Search ChatGPT export data.
- Organize ChatGPT conversation history.
- Import ChatGPT export into SQLite.
- Read and parse ChatGPT conversations.json.
- Preserve ChatGPT export attachments and branches.
- Export AI conversations from multiple providers.
- Search ChatGPT and Grok history in one place.
- AI conversation archive and personal AI data portability.
- Local-first AI conversation manager.
- Open-source ChatGPT history manager.
- S3-compatible backup for AI conversation archives.

### 10.2 Keyword clusters

| Cluster | Example phrases | Recommended content |
|---|---|---|
| ChatGPT export management | manage ChatGPT export data, ChatGPT export manager, ChatGPT export viewer | Product landing page and import guide |
| ChatGPT export parsing | conversations.json format, ChatGPT export JSON parser, ChatGPT export attachments | Technical format guide with evidence levels |
| Conversation search | search ChatGPT history, search exported AI conversations, organize AI chats | Search feature page and tutorials |
| Cross-provider archive | AI conversation archive, multi-provider chat history, AI data portability | Product overview and comparison |
| Local-first/privacy | local ChatGPT archive, private AI chat backup, offline conversation archive | Privacy and architecture page |
| Storage/backup | S3-compatible AI archive backup, cloud backup for ChatGPT export | Storage guide when implemented |
| Developer ecosystem | ChatGPT export parser Python, AI archive SDK, conversation export schema | API/adapter documentation when available |

### 10.3 SEO page plan

Create focused pages only when they can provide substantive, maintained information:

1. `/manage-chatgpt-export-data/` — explain the problem and Rellune workflow.
2. `/chatgpt-export-viewer/` — how to inspect and browse an export.
3. `/search-chatgpt-history/` — search and organization capabilities.
4. `/ai-conversation-archive/` — provider-independent archive concept.
5. `/chatgpt-export-format/` — evidence-based format guide with version caveats.
6. `/data-portability/` — normalized archive and limitations.
7. `/privacy-local-first/` — data handling, local storage, and retention.
8. `/developer-adapters/` — adapter contracts and contribution path.
9. `/cloud-storage-s3/` — only after a real supported implementation exists.

These are proposed content routes, not existing website URLs.

### 10.4 SEO quality rules

- Use one descriptive H1 and clear section headings.
- Write accurate page titles and meta descriptions.
- Explain what Rellune currently supports versus what is planned.
- Include screenshots/diagrams with descriptive alt text when available.
- Link to primary documentation, release notes, and source code.
- Keep export-format claims evidence-based and version-qualified.
- Add structured data only when it accurately represents the page and product.
- Publish tutorials that solve real tasks, not thin pages for every keyword variation.
- Do not imply endorsement, partnership, or official affiliation with OpenAI, xAI, Google, Anthropic, or cloud vendors.
- Keep pages fast, accessible, mobile-friendly, and text-readable.
- Measure search impressions, qualified visits, installs, successful imports, and retention—not rankings alone.

### 10.5 Suggested homepage metadata

**SEO title:** Rellune — Open-Source AI Conversation Archive & ChatGPT Export Manager

**Meta description:** Import, preserve, search, organize, and export ChatGPT and Grok conversation histories in a private, local-first archive. Built for AI data portability.

**Short description:** A provider-independent archive for your AI conversations and the knowledge inside them.

---

## 11. Product principles and non-negotiable constraints

1. **User ownership:** users must be able to export their archive without vendor lock-in.
2. **Privacy by default:** local-only operation remains a first-class mode.
3. **Source preservation:** normalization must not silently destroy provider-specific information.
4. **Traceability:** derived knowledge must link back to source records.
5. **Provider neutrality:** no provider owns the canonical model.
6. **Protocol neutrality:** MCP/A2A/API are adapters, not the domain model.
7. **Incremental processing:** large archives must not require loading everything into memory.
8. **Idempotency:** retrying an import must not silently duplicate data.
9. **Explicit retention:** raw sources, artifacts, indexes, and backups have visible retention/deletion behavior.
10. **Rebuildability:** search indexes and derived knowledge should be rebuildable when practical.
11. **Evidence-driven compatibility:** never claim full support for undocumented formats without test evidence.
12. **No silent scope creep:** the vision catalog does not override the Product Definition or accepted ADRs.
13. **No forced cloud:** hosted services and remote storage remain optional.
14. **No opaque AI enrichment:** users can inspect, correct, and delete derived data.

## 12. Major risks and unresolved questions

| Question / risk | Why it matters | Required next step |
|---|---|---|
| Which user segment has the strongest pain and willingness to pay? | A broad vision may hide a weak initial market | Interviews and usage experiments |
| How complete are real ChatGPT and Grok adapters? | MVP trust depends on data preservation | Complete real-export gate |
| What is the correct retention default? | Raw exports may contain sensitive data | Threat model and user testing |
| Should cloud backup be client-side encrypted? | Key ownership and recovery are difficult | Security design before implementation |
| Which S3 providers should be supported first? | Compatibility and cost differ | Capability matrix and integration tests |
| When is PostgreSQL justified? | Hosted concurrency and tenancy add cost | Evidence from multi-user requirements |
| How should multi-device sync work? | Sync conflicts can corrupt or duplicate data | Event/change model and conflict design |
| Which AI-derived knowledge is genuinely useful? | AI features can add cost without retention value | Prototype and quality evaluation |
| How should contributors license work? | External contributions affect IP and distribution | DCO/CLA and legal review |
| What name should be protected? | Product identity and search positioning | Trademark/name review |

## 13. Governance and document maintenance

This catalog is a living document, but it must not become an uncontrolled wishlist.

- Product Definition remains the authority for MVP scope.
- Architecture Decision Records remain the authority for accepted technical decisions.
- GitHub Issues track individual proposals and implementation work.
- GitHub Project tracks workflow status and priority.
- Roadmap documents summarize intended sequencing.
- Changelog and releases record what actually shipped.
- This catalog records the wider vision and candidate capabilities.

Update this document when:
- a significant new capability area is accepted into the vision;
- an idea is promoted, deferred, or rejected for strategic reasons;
- a storage/provider/integration strategy changes;
- a release changes the verified capability baseline;
- naming, licensing, or contributor policy changes.

Every significant change should include a date and a short rationale. Do not rewrite history to make a proposed idea look like an earlier commitment.

## 14. Immediate recommended next steps

1. Complete real sanitized ChatGPT and Grok validation; do not distract the MVP team with cloud storage or AI knowledge features before the release gate.
2. Add an `idea` issue intake template and labels, then link it from the README and contribution guide.
3. Keep the product vision catalog separate from the MVP Product Definition.
4. Run user interviews around export management, archive search, and cross-provider continuity.
5. Create a storage research ADR only when user evidence supports cloud backup or hosted use.
6. Prototype an S3-compatible object-store adapter behind a narrow interface only after local retention/backup requirements are stable.
7. Revisit hosted PostgreSQL and multi-device sync only when there is a validated concurrency or collaboration need.
8. Publish focused SEO pages based on actual supported workflows and evidence.

## 15. Related project documents

- [Product Definition](Product-Definition.md)
- [Release Boundaries](Release-Boundaries.md)
- [System Architecture](../architecture/System-Architecture.md)
- [Canonical Data Model](../architecture/Canonical-Data-Model.md)
- [Import/Export Architecture](../architecture/Import-Export-Architecture.md)
- [Interoperability Architecture](../architecture/Interoperability-Architecture.md)
- [MVP Roadmap](../development/MVP-Roadmap.md)
- [Project Status](../development/PROJECT-STATUS.md)
- [Project Governance](../PROJECT-GOVERNANCE.md)
- [Contributing Guide](../../CONTRIBUTING.md)
- [SEO and Visual Asset Guide](../SEO-AND-VISUAL-ASSETS.md)

## 16. External naming and compatibility disclaimer

Rellune is an independent project. Product and provider names are used only to describe compatibility targets and user search intent. Unless explicitly announced in a separate, verifiable agreement, Rellune is not affiliated with, endorsed by, or sponsored by OpenAI, Anthropic, Google, xAI, Amazon Web Services, Cloudflare, Backblaze, Wasabi, or MinIO.

---

**Document status reminder:** This is the broad product vision and candidate capability catalog. It does not declare every listed feature approved or implemented. The current MVP scope and accepted ADRs remain authoritative.
