# Rellune — Post-MVP Product Roadmap

**Document type:** Product and engineering master roadmap  
**Status:** Proposed execution baseline; not a release commitment  
**Owner:** Product/Governance authority  
**Canonical implementation branch:** `develop`  
**Last reviewed:** 2026-12-24

> This roadmap extends the current MVP definition. It does not change MVP scope, approve every listed capability, or claim that future capabilities are implemented. The current Product Definition and accepted ADRs remain authoritative for the MVP. Each phase requires its own discovery, security review, acceptance criteria, and release decision.

## 1. Product destination

Rellune aims to become a **personal AI knowledge infrastructure**: a provider-independent, user-controlled system that preserves AI interactions and the intellectual work accumulated through them, makes that material discoverable, turns selected parts into traceable knowledge, and carries authorized context between providers and tools.

Rellune is not intended to become merely:
- a chat transcript viewer;
- a provider-specific export converter;
- an opaque AI memory service;
- a mandatory cloud account or synchronization service;
- an autonomous agent with unrestricted access to private archives.

The durable product asset is the user's portable, inspectable, and recoverable knowledge archive. Search indexes, summaries, embeddings, graphs, and context packages are derived projections, not replacements for source evidence.

## 2. Product principles and constraints

1. **User ownership and portability:** users can inspect, export, back up, restore, and delete their data.
2. **Local-first by default:** core archive access must remain useful without a hosted service. Remote processing and synchronization are explicit opt-ins.
3. **Raw plus canonical:** preserve original source evidence where retention is enabled; normalize into a versioned provider-independent model without silently erasing unknown fields.
4. **Provenance everywhere:** derived facts, summaries, decisions, search results, and context packages link to source records and transformations.
5. **Human control:** AI-derived knowledge is reviewable, correctable, and removable. Never silently rewrite source records.
6. **Least privilege:** integrations receive narrow, revocable scopes and only the selected context.
7. **Rebuildability:** search indexes, embeddings, summaries, and graph projections are versioned and rebuildable where practical.
8. **Provider and protocol neutrality:** provider adapters, MCP, A2A, and future protocols remain integration boundaries around stable domain/application contracts.
9. **Evidence-based support:** a provider name in a dropdown is not proof of compatibility. Claims require real-export evidence, tests, and documented limitations.
10. **Privacy-preserving business:** do not monetize, profile, or analyze private archive contents for Rellune's own business purposes.
11. **No silent data movement or loss:** disclose processing, exclusions, transformations, retention, deletion, and network transfers.
12. **No overengineering:** select infrastructure only after workload benchmarks, user research, and operational cost analysis.

## 3. Product maturity model

| Stage | Product outcome | Release gate |
|---|---|---|
| Alpha → MVP | Reliable local archive for validated initial providers | Real-export validation, integrity, security, recovery, usability, and documented limitations |
| V1 — Archive Product | A dependable daily-use archive with efficient search, organization, diagnostics, and portability | Usability tests, large-archive benchmarks, recovery and deletion evidence |
| V1.5 — Context Portability | User-selected context can be packaged and handed to another provider/tool | Traceability, token-budget correctness, user review, explicit consent, and destination validation |
| V2 — Personal Knowledge | Conversations can produce reviewable, source-linked knowledge and decisions | Extraction quality, correction/deletion propagation, provenance, and user-value evidence |
| V2.5 — Context Intelligence | Relevant context can be retrieved and assembled for a task | Retrieval evaluation, groundedness, privacy boundaries, and measurable handoff improvement |
| V3 — Developer Platform | Stable local APIs/SDKs and authorized integrations enable an ecosystem | Stable contracts, versioning, threat model, developer demand, and support model |
| V3.5 — Collaboration & Enterprise | Optional governed multi-user/team deployment | Validated buyer demand, tenant isolation, RBAC, audit, retention, compliance and operating economics |

Stages are capability gates, not promises to ship every feature. A stage may be split, reordered, narrowed, or stopped based on evidence.

## 4. Workstreams and release scope

### Phase 0 — MVP acceptance and production-minded hardening

**Purpose:** prove the current product baseline before expanding scope.

- Complete the cross-provider gate in [Issue #13](https://github.com/totalbrain/Rellune/issues/13).
- Complete ChatGPT evidence in [Issue #15](https://github.com/totalbrain/Rellune/issues/15) and independently validate Grok.
- Close adapter contract and compatibility gaps tracked in [#8](https://github.com/totalbrain/Rellune/issues/8) and [[ #19 ](https://github.com/totalbrain/Rellune/issues/19)](https://github.com/totalbrain/Rellune/issues/19).
- Establish reproducible benchmark thresholds through [#11](https://github.com/totalbrain/Rellune/issues/11).
- Verify archive integrity, deterministic export, migration, backup/restore, deletion, retention, logs, and privacy.
- Complete clean-install, CLI usability, operator documentation, and defect triage.
- Record an explicit outcome: ready, ready with limitations, or not ready.

**Exit:** no material data-loss/security blocker; documented provider limits; recovery and deletion behavior tested; authorized release decision. A parser pass alone is insufficient.

### Phase 1 — V1: Unified Archive Product

**User outcome:** a dependable product users can open regularly to find, understand, organize, and move their AI history.

Candidate capabilities:
- Accessible desktop/local UI with onboarding, archive selection, import preview, progress, diagnostics, and actionable errors.
- Unified search with metadata filters, exact phrase, date/provider/project/content filters, and search result provenance.
- Conversation reader with branch navigation, content-part rendering, attachment/artifact references, and source metadata.
- Organization: projects, tags, collections, saved views, bookmarks, notes, bulk actions, and safe deletion.
- Incremental/snapshot import with duplicate-safe reconciliation, resumability where feasible, and import diff reports.
- Archive Health & Preservation Audit (related to [[ #18 ](https://github.com/totalbrain/Rellune/issues/18)](https://github.com/totalbrain/Rellune/issues/18)).
- Versioned portable archive format, loss report, integrity manifest, and restore verification.
- Multi-archive/account boundaries where the data model and UX justify them.
- Accessibility, keyboard navigation, localization readiness, and clear empty/error/loading states.

**Do not assume:** a web/cloud UI, vector database, background daemon, or hosted account is necessary. Validate the simplest interface that supports daily jobs.

**Exit evidence:** moderated usability tests with target users; search task success and time-to-find baseline; large archive benchmark; restore and deletion tests; user feedback demonstrating repeat value.

### Phase 2 — V1.5: Context Portability and Handoff

**User outcome:** carry a selected, inspectable slice of work from one assistant/tool to another.

Candidate capabilities:
- Explicitly selected context packages for a conversation, project, task, or research topic.
- Include source references, timestamps, decisions, unresolved questions, constraints, and relevant artifacts.
- Branch-aware context selection; do not merge alternate branches into a false single history.
- Token-budget-aware packaging with a transparent inclusion/exclusion report.
- Provider-specific rendering/adaptation at the boundary, while keeping the package schema provider-neutral.
- Preview, edit, approve, export, and revoke before any external transfer.
- User-initiated handoff through clipboard/file first; authorized connectors later.
- Handoff receipts and destination feedback without claiming the target model understood the context.

**Security gate:** no silent injection, no automatic account access, no provider credential collection, no cross-account leakage, and no unapproved external transmission.

**Exit evidence:** representative handoff tasks outperform manual context reconstruction; source traceability remains inspectable; users understand exactly what leaves the local archive.

### Phase 3 — V2: Personal Knowledge and Memory

**User outcome:** turn repeated conversations into useful, durable, reviewable knowledge.

Candidate capabilities:
- Extract candidate entities, topics, facts, claims, decisions, requirements, questions, tasks, code references, and project context.
- Decision records with rationale, alternatives, status, date, and source links.
- Project knowledge spaces and timelines.
- User-reviewed summaries and evolving project briefs.
- Duplicate/near-duplicate detection and contradiction/staleness candidates.
- Explicit confidence, evidence, extraction model/version, and review state.
- User correction, merge, split, pin, suppress, and deletion workflows.
- Derived-data dependency tracking so source deletion or correction invalidates affected projections.
- Optional local model support and opt-in external model processing with disclosure and cost controls.

**Non-goals:** silently asserting uncertain facts as truth, treating generated summaries as source records, or maintaining an opaque global user profile.

**Exit evidence:** measured extraction precision/recall on consented or synthetic evaluation sets; user acceptance and correction rates; source traceability; deletion/correction propagation; measurable repeat usage.

### Phase 4 — V2.5: Intelligent Retrieval and Context Engine

**User outcome:** assemble the smallest sufficient, source-grounded context for a specific task.

Candidate capabilities:
- Hybrid retrieval: lexical/FTS, metadata filters, and optional semantic/vector retrieval.
- Reranking and context selection with explainable relevance signals.
- Task/project scoping and explicit exclusions.
- Token-budget management and context compression with source references.
- Freshness, conflict, and confidence signals.
- Evaluation datasets for recall, precision, groundedness, omission, and leakage.
- Pluggable embedding/reranking providers; local options where feasible.
- Retrieval traces and reproducible context-package versions.

**Architecture guardrail:** begin with the current SQLite/FTS foundations. Add vector storage only when measured retrieval quality or scale requires it. A knowledge graph is a projection/use case, not a mandatory foundational database.

**Exit evidence:** benchmarked improvement over lexical baseline on representative user tasks, acceptable latency/cost, no cross-scope leakage, and traceable answers/context.

### Phase 5 — V3: Developer Platform and Integrations

**User outcome:** other applications can use Rellune's archive and context capabilities through stable, permissioned interfaces.

Candidate capabilities:
- Versioned local application API with explicit resource and permission scopes.
- Python and TypeScript SDKs only after API contracts stabilize.
- Read-only integrations first; write actions require explicit confirmation and audit.
- Optional MCP server/client adapters where user workflows justify them.
- Webhooks/events for local integrations; remote callbacks only with a threat model.
- Provider connectors only through documented, authorized APIs or user-provided exports.
- Plugin/integration catalog, compatibility matrix, examples, and developer documentation.
- API compatibility policy, rate/resource limits, audit logs, revocation, and secret storage.

**Exit evidence:** external developers can build a useful integration without relying on internal database schemas; stable versioning and security review; validated integration demand.

### Phase 6 — V3.5: Collaboration and Enterprise

**User outcome:** teams can manage shared knowledge without weakening individual ownership or privacy.

Candidate capabilities:
- Optional team workspaces and explicit shared collections.
- Tenant isolation, RBAC, invitations, offboarding, and audit trails.
- Per-resource sharing and revocation; no implicit sharing of personal archives.
- Retention, legal hold, export, deletion, and administrator policies.
- Self-hosted or hosted deployment options based on validated demand.
- SSO/SCIM and enterprise controls only when customer requirements justify them.
- Backup, disaster recovery, monitoring, incident response, and support operations.
- Compliance mapping and independent security assessment before making compliance claims.

**Exit evidence:** validated paying design partners, threat model, isolation tests, operational runbooks, support economics, and legal/privacy review.

## 5. Indicative Gantt schedule

The following is a planning hypothesis, not a committed release calendar. It assumes MVP gate closure around 2027-02-22, one small core engineering team, timely access to test data, and no major security or provider-format blocker. A solo-maintainer schedule may take materially longer. Re-estimate each phase using actual throughput and discovery results.

```mermaid
gantt
    title Rellune — MVP to Mature Product (Indicative)
    dateFormat YYYY-MM-DD
    axisFormat %b %Y
    todayMarker off

    section MVP Gate
    Real-provider validation and release decision :mvp, 2026-12-28, 56d

    section V1 — Unified Archive
    Product discovery and UX validation :v1a, 2027-02-23, 26d
    UX shell and daily archive workflows :v1b, 2027-03-21, 41d
    Search, organization, diagnostics and portability :v1c, 2027-04-01, 76d
    V1 hardening and usability gate :v1d, 2027-06-16, 15d

    section V1.5 — Context Handoff
    Context package contract and threat model :h1, 2027-07-01, 31d
    Preview, selection and token-budget engine :h2, 2027-08-01, 46d
    Provider handoff experiments and evaluation :h3, 2027-09-16, 30d

    section V2 — Knowledge
    Knowledge schema and evaluation set :k1, 2027-10-16, 31d
    Extraction, provenance and review workflows :k2, 2027-11-16, 92d
    Decision/project memory and correction lifecycle :k3, 2028-02-16, 45d

    section V2.5 — Context Intelligence
    Hybrid retrieval evaluation :r1, 2028-04-01, 45d
    Ranking, compression and context quality :r2, 2028-05-16, 61d

    section V3 — Developer Platform
    Local API contracts and permissions :p1, 2028-07-16, 62d
    SDK and first authorized integrations :p2, 2028-09-16, 76d

    section V3.5 — Teams
    Customer discovery and security architecture :e1, 2028-12-01, 62d
    Team workspace pilot and operational readiness :e2, 2029-02-01, 120d
```

### Replanning rules

- Use estimates, not promises. Keep baseline dates and actual dates separate.
- Reforecast after every phase discovery and at least once per milestone.
- Do not start a dependent phase merely because its calendar date arrives.
- If the MVP gate slips, downstream dates move; do not compress security or validation to preserve an arbitrary date.
- Limit concurrent workstreams to the team's actual capacity. For a solo maintainer, prefer one active product epic plus essential maintenance.
- Each milestone requires a written decision: continue, narrow, defer, or stop.

## 6. Cross-cutting engineering roadmap

| Domain | Required evolution |
|---|---|
| Canonical model | Explicit schema versions, migrations, extension namespaces, provenance, stable identity, compatibility policy |
| Storage | SQLite baseline; measure before adding databases; clear source-of-truth vs derived projection boundaries |
| Search | FTS baseline, query evaluation, metadata filters; optional vector index behind an interface |
| Attachments | Safe extraction, content type/size limits, checksums, previews, lifecycle and deletion |
| Import | Idempotency, resumability, incremental snapshots, drift detection, rollback and actionable diagnostics |
| Security | Threat model, sandboxed parsing, path traversal defense, encryption options, secrets handling, least privilege |
| Privacy | Data-flow inventory, consent, minimization, retention, deletion propagation, no sensitive telemetry |
| Reliability | Backup/restore drills, integrity audit, crash recovery, migration testing, observability without private content |
| UX | Onboarding, accessibility, keyboard use, responsive layouts, localization, user research |
| AI processing | Opt-in, model/provider transparency, cost controls, local options, provenance, review and correction |
| API | Stable use-case contracts, versioning, authorization scopes, audit, rate/resource limits |
| Delivery | CI, reproducible builds, dependency review, signed artifacts, SBOM/provenance where practical, release checklist |

## 7. Product discovery and commercial validation

Do not infer market demand from technical interest. Before committing to a broad V1 or hosted platform:

1. Interview target users across AI power users, developers, researchers, and privacy-conscious users.
2. Observe real workflows: importing, finding a known answer, recovering project context, switching providers, and restoring an archive.
3. Measure frequency and severity of the problem, current workarounds, and repeat usage.
4. Test a narrow prototype before implementing a large feature.
5. Validate willingness to pay separately for convenience, support, hosted sync, team governance, or integrations.
6. Compare alternatives and switching costs; document why users would choose Rellune.
7. Avoid a business model based on selling, profiling, or training on private archive content.
8. Treat pricing, hosted service, and enterprise packaging as hypotheses until tested with prospective buyers.

### Initial segments to test

| Segment hypothesis | Pain to validate | Possible value metric |
|---|---|---|
| AI power users | Histories fragmented across providers | Time to find/reuse prior work |
| Software developers | Decisions and code buried in chats | Time to recover project context |
| Researchers/knowledge workers | Long-running research is hard to retrieve | Evidence retrieval and citation quality |
| Privacy-conscious users | Concern about cloud lock-in and data control | Local ownership, restore, deletion confidence |
| Small teams | Shared knowledge without uncontrolled data exposure | Permission-safe reuse and governance |

## 8. Architecture boundaries for future work

Keep these boundaries explicit:

- **Provider adapters** parse external formats and map them into application/domain contracts.
- **Raw archive** preserves original evidence under user-controlled retention.
- **Canonical store** is the authoritative normalized record.
- **Derived projections** include FTS, embeddings, summaries, entities, decisions, and graphs; they can be rebuilt and carry model/schema versions.
- **Knowledge services** create candidate knowledge records with provenance and review state.
- **Context engine** selects and packages data but does not silently transmit it.
- **Integration layer** handles explicit authorization, narrow scopes, revocation, and audit.
- **UI/API** call application services, not storage internals.

Do not prematurely introduce microservices, distributed event buses, mandatory cloud storage, a separate graph database, or multi-tenant infrastructure. Revisit only when measurable scale, team, or deployment needs justify the operational cost.

## 9. Security, privacy, and legal gates

Every phase that introduces new data processing must update the data-flow inventory and threat model.

- Define what data is stored, derived, transmitted, logged, cached, backed up, and deleted.
- Keep secrets, credentials, personal exports, private prompts, and real attachments out of GitHub.
- Use synthetic fixtures; sanitized fixtures require review and a documented sanitization process.
- Encrypt sensitive local data where the threat model and platform support it; document key recovery limitations.
- Make remote model processing opt-in and disclose provider, payload scope, retention assumptions, and cost.
- Ensure deletion reaches canonical records, source retention, search indexes, embeddings, summaries, graph projections, caches, and backups according to documented retention semantics.
- Do not claim GDPR, SOC 2, ISO 27001, or other compliance without scoped legal review, implemented controls, and independent evidence.
- Review provider terms, API authorization, export rights, copyright, and third-party processing before enabling integrations.

## 10. Governance, branches, and delivery workflow

Follow [Branch and Documentation Governance](../development/BRANCH-AND-DOCUMENTATION-GOVERNANCE.md):

- Implement product code, tests, ADRs, and current documentation on short-lived branches from `develop`.
- Open normal PRs into `develop`; no direct changes to managed branches.
- Keep `alpha` as a coherent candidate snapshot.
- Keep `beta` and `main` documentation-only until the explicit MVP Beta promotion gate is accepted.
- Never automatically synchronize branches or assume a roadmap document belongs on every branch.
- Every feature issue must include user problem, scope/non-goals, dependencies, security/privacy impact, acceptance criteria, evidence, and release target.
- Every PR must link its issue, state tests actually run, describe migration/security impact, and include documentation updates.
- An AI agent may draft and implement within authorized scope but cannot self-approve governance, bypass protections, merge its own work, or publish a release.

### Suggested Project workflow

Use the existing project lifecycle vocabulary where configured:
`Inbox → Triage → Backlog → Ready → In Progress → Blocked → In Review → Validation → Done`.

Use GitHub `Status` for the board's coarse execution state only if the existing workflow configuration expects it. Do not silently change automation or field semantics. A task is Done only after implementation, tests, docs, privacy/migration review, and evidence are complete.

## 11. Proposed epic decomposition

Create or maintain one epic per independently deliverable outcome. These are proposals; check for existing issues before creating duplicates.

| Epic | Proposed outcome | Dependencies |
|---|---|---|
| E0 — MVP Acceptance | Validated initial product and release decision | #13, #15, #8, #11, [ #18 ](https://github.com/totalbrain/Rellune/issues/18), [ #19 ](https://github.com/totalbrain/Rellune/issues/19) |
| E1 — V1 Product UX | Daily-use local product workflows and accessible UI | E0; user research |
| E2 — Search & Organization | High-quality search, filters, saved views, notes, collections | E0, E1 |
| E3 — Import Intelligence | Incremental imports, snapshot diff, resumability, drift diagnostics | E0, #17, [ #19 ](https://github.com/totalbrain/Rellune/issues/19) |
| E4 — Archive Trust | Integrity audit, portable archive, restore and deletion assurance | E0, [ #18 ](https://github.com/totalbrain/Rellune/issues/18) |
| E5 — Context Portability | Context package, preview, token budget, handoff | E1, E2, security design |
| E6 — Personal Knowledge | Source-linked facts, topics, decisions, project memory | E4, E5, evaluation data |
| E7 — Context Intelligence | Hybrid retrieval, ranking, compression, context evaluation | E2, E6 |
| E8 — Developer Platform | Versioned local API, SDK, authorized integrations | Stable service contracts, threat model |
| E9 — Team & Enterprise | Shared workspaces, isolation, RBAC, audit, operations | E8, validated buyer demand |

Avoid a single enormous epic. Split each epic into vertical slices small enough for a reviewable PR and independently testable acceptance criteria.

## 12. Metrics and phase gates

Establish baseline measurements before setting numeric targets.

| Metric | What it demonstrates |
|---|---|
| Source-to-canonical coverage and unexplained loss | Preservation fidelity |
| Import success, retry, and duplicate rates | Import reliability |
| Time-to-find and search task success | Retrieval usefulness |
| Restore success and deletion correctness | User trust |
| Repeat usage and retained active users | Product value |
| Context handoff task success | Continuity value |
| Knowledge precision, correction, and acceptance | Extraction quality |
| Retrieval groundedness and leakage tests | Context safety |
| Integration adoption and developer time-to-first-success | Platform value |
| Paid conversion / willingness to pay | Commercial viability |

No phase is accepted solely because all planned features were coded. Require user evidence, technical evidence, security/privacy review, and explicit release authority.

## 13. Immediate next actions

1. Complete MVP gate work already tracked; do not dilute the current release focus.
2. Audit existing Stage 8–10 issues and the Project #12 board before creating new epics.
3. Reconcile this roadmap with the existing Capability Catalog, Release Boundaries, Product Definition, and ADRs.
4. Establish V1 user research and UX acceptance criteria.
5. Select the first V1 vertical slice only after repository inventory and user evidence.
6. Create a versioned milestone plan and Gantt baseline after capacity and dependencies are known.
7. Implement one short-lived feature branch and PR at a time; run focused tests and report exact results.

## 14. Tracking epics created

- [#27 — V1.5 Context Portability](https://github.com/totalbrain/Rellune/issues/27)
- [#28 — V2.5 Intelligent Retrieval](https://github.com/totalbrain/Rellune/issues/28)
- [#29 — V3 Developer Platform](https://github.com/totalbrain/Rellune/issues/29)
- [#30 — V3.5 Team & Enterprise](https://github.com/totalbrain/Rellune/issues/30)
- [#31 — V1 Daily-use Archive Product](https://github.com/totalbrain/Rellune/issues/31)
- [#32 — V2 Personal Knowledge](https://github.com/totalbrain/Rellune/issues/32)

## 15. Related sources of truth

- [Product Vision](VISION.md)
- [Capability Catalog](CAPABILITY.md)
- [Product Definition](Product-Definition.md)
- [Release Boundaries](Release-Boundaries.md)
- [System Architecture](../architecture/System-Architecture.md)
- [Canonical Data Model](../architecture/Canonical-Data-Model.md)
- [Interoperability Architecture](../architecture/Interoperability-Architecture.md)
- [Branch and Documentation Governance](../development/BRANCH-AND-DOCUMENTATION-GOVERNANCE.md)
- [MVP readiness gate #13](https://github.com/totalbrain/Rellune/issues/13)

---

**Authority note:** This roadmap is a sequencing proposal. It does not amend the MVP contract, accepted architecture decisions, Project workflow configuration, branch policy, or release authority.
