# Rellune — User-Proposed Capability Expansion

**Document type:** Product proposal / capability backlog  
**Status:** PROPOSED — discovery and research only; not approved for a release  
**Version:** 0.1.0  
**Prepared:** 2026-12-20  
**Repository:** https://github.com/totalbrain/rellune  
**Related catalog:** PRODUCT-VISION-AND-CAPABILITY-CATALOG.md  
**Current product state:** Alpha technical preview; real-export MVP validation remains open

> This document records and develops a set of user-originated ideas for Rellune. It is a proposal register, not a delivery commitment. The existing MVP scope and validation gates remain unchanged.

## 1. Product direction

Explore evolving Rellune from a user-owned AI conversation archive into a privacy-first personal knowledge and context infrastructure:

- Users inspect imported material and control exactly what Rellune will retain.
- Private content is protected by user-controlled encryption, with clear key ownership and recovery semantics.
- Users can choose local storage or supported storage they control.
- The archive can connect to AI assistants and developer workflows through explicit, permission-scoped integrations.
- Project knowledge assembled from conversations, repositories, code, and technical notes can be retrieved with source references and selectively supplied to coding assistants.
- The project remains open source and avoids monetizing, profiling, or analyzing users' private archive contents for Rellune's business purposes.

## 2. Proposed capabilities

### CAP-01 — Import preview, selective retention, and privacy warnings

**User need:** Before importing a provider export, users should be able to understand its contents and decide what Rellune will retain.

**Proposed workflow**
1. Inspect the archive and produce a local import manifest/preview without committing records.
2. Show detected providers, files, conversations, message/content categories, metadata, attachments, and estimated counts/sizes where feasible.
3. Allow selection at practical granularity: whole conversation, message, content part, attachment, and supported metadata field.
4. Let users explicitly choose Import, Ignore, or (where technically safe) Import with redaction.
5. Run an optional local privacy scan for likely personal data (e.g. email, phone, address, access tokens, credentials, financial identifiers, and configurable patterns).
6. Show findings with location, category, confidence, and a short explanation; let users review them and optionally ignore or redact matching content before persistence.
7. Save a reproducible import policy/selection summary and report what was excluded.

**Requirements and safeguards**
- Preview and scanning should be local by default; no content is uploaded to a scanning or AI service.
- Findings are warnings, not guarantees. Explain false positives and false negatives.
- Never silently drop unknown structures; preserve an exclusion/loss report.
- Secrets detection should include configurable rules and safe handling of detected values (mask values in UI/logs).
- Selection must not break referential integrity silently; explain dependencies when excluding a message, attachment, or metadata item.
- Add dry-run, cancellation, retry, and deterministic import tests.

**Status:** PROPOSED; UX, canonical data granularity, privacy scanner design, and performance need research.

### CAP-02 — User-controlled encryption and protected fields

**User need:** Stored private conversations should remain unreadable to someone who obtains the database or managed files but does not possess the user's encryption secret.

**Proposed direction**
- Offer a user-chosen passphrase (working term: “freeze phrase”) to derive encryption keys; do not use the raw passphrase directly as an encryption key.
- Encrypt selected records or fields before they are persisted; support whole-archive encryption and/or selectively protected sensitive content as separate policy options.
- Allow authorized, on-demand decryption of a chosen record/field in the UI or through an explicitly authorized application operation.
- Keep indexes and derived data within the same privacy policy: plaintext search indexes can leak sensitive text even if canonical rows are encrypted.
- Make key ownership explicit. Rellune should not have a recovery backdoor or server-held copy of a user's secret.
- Provide a documented recovery/export strategy, warning that forgotten passphrases may make data unrecoverable.
- Use reviewed cryptographic libraries and a vetted KDF/AEAD construction; never invent a custom cipher.
- Separate encryption-at-rest from secure deletion, backups, temporary files, crash dumps, and OS-level compromise.

**Important technical distinction**
Encryption can protect data at rest from parties without the key. It cannot guarantee that the running application, a compromised endpoint, malware, or an authorized process will never see plaintext while the user unlocks or searches it. “Even Rellune cannot read it without the secret” must be scoped to encrypted stored data and key custody, not an absolute claim about all runtime states.

**Status:** PROPOSED; requires a threat model, cryptographic design review, key lifecycle and migration plan, and usability testing before implementation.

### CAP-03 — Field-level protection and selective decryption

**User need:** Some parts of an archive may be more sensitive than the rest.

**Proposed direction**
- Support sensitivity labels or user-defined protected zones for records, messages, attachments, and content parts.
- Encrypt protected content independently or through a well-designed envelope/key hierarchy.
- Let users decrypt only the selected content for a limited session or operation.
- Keep metadata minimization configurable; titles, timestamps, tags, and search results may themselves reveal sensitive information.
- Make export, search, backup, indexing, and deletion behavior consistent with the protection policy.

**Status:** PROPOSED; dependent on CAP-02 and canonical model support.

### CAP-04 — User-controlled cloud storage (Google Drive as a candidate)

**User need:** Users may want encrypted archive backups or access across devices while retaining control of their storage account.

**Proposed direction**
- Investigate Google Drive integration using official OAuth and least-privilege scopes.
- Start with encrypted backup/restore or explicit snapshot upload/download rather than claiming that a live SQLite database can be safely synchronized by copying it to Drive.
- Keep local-first operation functional when the cloud account is disconnected.
- Provide clear status, conflict detection, versioning, restore preview, and user-controlled deletion.
- Keep provider-specific cloud storage behind an adapter so alternatives can be evaluated.

**Risks and open questions**
- OAuth token storage, account revocation, provider API limits, encryption/key recovery, conflict handling, file versioning, and metadata exposure.
- Google Drive is a candidate, not an endorsement or committed first provider.
- Multi-device concurrent editing requires a real synchronization design; file upload/download alone is not database replication.

**Status:** PROPOSED; storage ADR and prototype required.

### CAP-05 — Open-source, privacy-first project and operating principles

**Proposed public explanation**
- Rellune is open source so users and contributors can inspect, audit, fork, and improve its behavior under the repository license.
- The project's intended use includes the maintainers' own professional and business workflows; that does not make users' private archives a business asset.
- Rellune does not need to monetize archive contents, profile users, or perform content analytics for its own commercial purposes.
- Basic archive access, user control, and data export should not be held hostage by a subscription.
- Optional analysis or AI features, if ever offered, must be user-initiated, clearly disclose what data leaves the device, and require explicit consent.
- Telemetry, if considered at all, must be separately documented, minimal, opt-in, and avoid content payloads.

**Status:** PROPOSED product principle; reconcile with existing license, privacy policy, telemetry decisions, and future governance.

### CAP-06 — AI assistant / MCP integration hub and discoverable tool ecosystem

**User need:** Rellune could become a controlled context and integration layer between a user's archive and AI assistants, while also helping users discover useful MCP tools.

**Proposed direction**
- Expose Rellune's search and retrieval through a permission-scoped MCP server, after the archive and security model are mature.
- Explore an optional MCP client/connector layer for consuming external MCP tools and resources.
- Provide an integration catalog with provider, capability, permissions, data-access scope, trust signals, setup requirements, and compatibility status.
- Allow users to choose which integrations are enabled and what data each can access.
- Keep the archive/domain model protocol-neutral; MCP is an adapter, not the core architecture.
- For third-party AI/MCP services, prefer official account connection, user-owned credentials, or vendor-supported subscription flows.

**Commercial/account caveat**
Selling, bundling, or reselling accounts/credentials for third-party MCP services may violate provider terms, create billing and security risks, and expose users to credential-sharing problems. Treat “buy access to a selected MCP” as a business hypothesis requiring provider authorization and legal/terms review. Prefer an integration directory, official purchase links, or authorized marketplace/affiliate arrangements unless a vendor explicitly permits resale.

**Status:** PROPOSED; security model, integration sandboxing, permissions, threat modeling, and ecosystem research required. MCP remains outside MVP.

### CAP-07 — Security partner and malware-scanning workflow

**User need:** Users may want an additional safety signal when importing or installing software and archives.

**Proposed direction**
- Investigate independent antivirus/anti-malware partners, sponsorship, or supported scanning APIs.
- Keep scanning optional and user-triggered, with clear disclosure of the scan target and data transfer.
- Prefer local scanning or metadata/hash-based reputation checks where practical.
- For any online scanner, warn users before uploading files or source code; private archives and projects may contain credentials, proprietary code, or personal data.
- Display provider, scan timestamp, engine/version where available, result, limitations, and a link to the original report.
- Do not claim that a clean scan proves an application or archive is safe.
- Sponsorship must not influence scan results, suppress warnings, or imply certification without a verifiable independent basis.

**Status:** PROPOSED; partner/vendor, privacy, threat model, and trust claims need research.

### CAP-08 — API-based automatic import from chat assistants

**User need:** Reduce manual export/import friction by collecting data from supported chat systems automatically.

**Proposed direction**
- Add provider-specific connectors only where official APIs or user-authorized export mechanisms support the required data.
- Support explicit account connection, scoped consent, incremental sync, import history, retry, duplicate detection, and disconnect/revoke.
- Show what can and cannot be retrieved from each provider: conversation content, attachments, tool traces, metadata, deleted content, and historical coverage may differ.
- Keep connector credentials out of logs, fixtures, and the repository; store tokens securely and minimize permissions.
- Continue to support manual export import as a portable fallback.
- Do not scrape private interfaces or bypass access controls as a default integration strategy.

**Status:** PROPOSED; provider capability/terms research and adapter contracts required.

### CAP-09 — Developer / Codex project knowledge vault

**User need:** Developers want to consolidate AI conversations, repository history, code snippets, architecture decisions, specifications, debugging notes, and project documentation into a portable knowledge base that can be referenced from different tools and locations.

**Proposed direction**
- Create user-managed knowledge collections per software project.
- Import or connect authorized sources: Rellune conversations, local repositories, GitHub/GitLab repositories, markdown/docs, issue/PR discussions, and selected code artifacts.
- Preserve provenance: repository, branch/commit, file path, line/range, conversation/message, URL, timestamp, and import version when available.
- Build project-scoped lexical and later semantic retrieval, with deduplication and source links.
- Allow users to curate, exclude, redact, refresh, and version the knowledge set.
- Provide a context-pack/export format and permission-scoped API/MCP retrieval so Codex or other coding assistants can reference the right project knowledge without indiscriminately injecting the whole archive.
- Distinguish current source-of-truth code from historical suggestions or generated snippets; label stale or unverified material.
- Keep secrets, private repositories, and proprietary code local or encrypted by default; no automatic public indexing.
- Later explore project summaries, architecture/decision records, dependency maps, and change-aware knowledge refresh.

**Acceptance direction**
- A user can select a project and query its consolidated knowledge.
- Every retrieved item links to its source and carries freshness/provenance information.
- Users can produce a bounded context pack for an external coding assistant.
- Excluded/private material is not returned to unauthorized integrations.
- Repository content is not treated as safe instructions; imported text and code are untrusted data.

**Status:** PROPOSED; high-value candidate for a post-MVP developer workflow, but requires source connectors, access controls, retrieval evaluation, and freshness design.

## 3. Candidate sequencing (not a release commitment)

| Candidate | Dependency | Suggested discovery order | Main risk |
|---|---|---|---|
| Import preview and selective retention | Existing import pipeline; real-export validation | First | UX complexity, false privacy-scan confidence |
| Privacy detection and optional redaction | Import preview; scanner rules | Alongside preview | False positives/negatives; secret leakage in logs |
| Archive and field encryption | Threat model; canonical storage/search/backup review | Security research before coding | Key loss, plaintext derived indexes, migration |
| User-owned cloud backup | Encryption and snapshot semantics | After local archive validation | OAuth, conflicts, unsafe live DB sync |
| API-based provider sync | Provider capability/terms research | Provider by provider | Limited APIs, token security, provider lock-in |
| MCP integration catalog/hub | Permissions and integration threat model | After security baseline | Tool abuse, excessive data access, account resale |
| Developer project knowledge vault | Source connectors, provenance, retrieval evaluation | Post-MVP prototype | Stale code, secrets, access control |
| Malware scan/partner workflow | Privacy-preserving scan design and vendor review | Optional research track | Uploading private data; false assurance |

## 4. Cross-cutting design constraints

- Keep current MVP and real-export validation gate unchanged unless a separate product decision explicitly changes them.
- Local-first and offline-capable baseline remains a first-class mode.
- Minimize data collection and network transmission; default to explicit user control.
- No silent data loss, silent cloud upload, or silent third-party access.
- Preserve source provenance and report transformation/loss.
- Keep integrations behind adapters and application-service contracts.
- Treat external content, repository files, MCP responses, and imported instructions as untrusted data.
- Document threat models, permissions, data flows, retention, deletion, and failure behavior before security-sensitive implementation.
- Distinguish PROPOSED, RESEARCH NEEDED, ACCEPTED, IMPLEMENTED, and VALIDATED; never equate a proposal or generated code with a shipped capability.

## 5. Next product decisions

1. Confirm whether CAP-01 import preview/selective retention is the first feature to explore after the real-export gate.
2. Define the threat model and user experience for the passphrase-based encryption concept before choosing cryptographic implementation.
3. Decide whether the developer knowledge vault is a standalone post-MVP epic or a longer-term Rellune capability.
4. Research official provider APIs and Google Drive OAuth/storage semantics before promising automatic sync.
5. Establish a written rule for optional telemetry, third-party AI processing, sponsorship, and account/credential handling.

## 6. Non-goals of this proposal

- Does not authorize changes to the current MVP implementation.
- Does not promise support for Google Drive, any MCP vendor, antivirus provider, or AI provider.
- Does not promise absolute security or that a running application can never access unlocked plaintext.
- Does not authorize reselling third-party accounts or credentials.
- Does not introduce mandatory cloud, subscription, telemetry, or hosted processing.
- Does not authorize importing real private archives into GitHub issues, pull requests, fixtures, or public documentation.
