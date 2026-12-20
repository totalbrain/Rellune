# Rellune — Product Vision

**Document type:** Strategic product vision  
**Status:** Long-term direction; not a release commitment  
**Version:** 1.0.0 | **Prepared:** 2026-12-20

## 1. Vision statement

Rellune aims to give people durable ownership and control of the knowledge they create through interactions with AI systems.

It will evolve from a dependable, local-first archive of AI conversations into provider-independent personal knowledge and context infrastructure: a system that preserves original interactions, makes accumulated work discoverable, helps users turn it into traceable knowledge, and allows them to carry selected context between providers, tools, and environments.

**Rellune preserves not only what users said to AI, but also the knowledge, decisions, context, relationships, and intellectual work accumulated through those interactions.**

## 2. The problem

AI-assisted work is distributed across providers, accounts, interfaces, export formats, projects, and devices. This creates persistent problems:

- Fragmented histories across providers and accounts.
- Poor retrieval of useful answers, code, decisions, and research as archives grow.
- Structural loss when branches, tool activity, multimodal parts, attachments, metadata, and source relationships are flattened.
- Provider lock-in and limited reuse of accumulated context elsewhere.
- Knowledge decay: important conclusions remain buried in conversations.
- Repeated context work as users re-explain projects, preferences, decisions, and constraints.
- Privacy and trust risks because archives may contain personal data, credentials, proprietary work, and sensitive context.

## 3. Intended users and jobs to be done

These are hypotheses to validate, not established market facts.

1. AI power users who need to preserve and search large multi-provider histories.
2. Software developers who want to consolidate AI-assisted engineering discussions, code, architecture decisions, and project documentation.
3. Researchers and knowledge workers who need retrieval across long-running work.
4. Privacy-conscious users who want local control or storage they own.
5. Provider-switching users who need to carry relevant history and context between assistants.
6. Developers building adapters, search tools, agents, and productivity integrations.
7. Teams and organizations that may need governed retention and retrieval, subject to separate demand and security validation.

## 4. Strategic product pillars

### 4.1 Preserve faithfully
Import user-authorized data from supported providers and formats. Preserve original evidence, structure, branches, timestamps, attachments, tool interactions, and provider-specific information wherever available. Normalization must not silently erase source meaning.

### 4.2 Organize and retrieve
Enable browsing, filtering, classification, relationships, and search across providers and projects while respecting account boundaries, lifecycle state, and privacy policy.

### 4.3 Turn interactions into traceable knowledge
Help users identify summaries, topics, entities, decisions, open questions, reusable code, and relationships. Derived knowledge must remain distinguishable from original source data, link to evidence, expose uncertainty, and be correctable and removable.

### 4.4 Carry context across tools
Enable portable archives and selective, authorized context sharing with AI assistants, coding tools, agents, and applications. Interoperability protocols are integration boundaries, not the core domain model.

### 4.5 Keep control with the user
Keep local-first use a first-class mode. Support user-selected storage and integrations only with explicit consent, clear scopes, revocation, and transparent data flows. Users should be able to inspect, export, and delete their data without vendor lock-in.

## 5. Product principles

1. **User ownership:** users control their archives and can export them in a documented portable format.
2. **Privacy by default:** local-only operation remains viable; remote processing is opt-in and explicit.
3. **Source preservation:** normalization never silently discards provider-specific or unknown information.
4. **Traceability:** derived facts, summaries, decisions, and retrieval results link to sources where feasible.
5. **Provider neutrality:** no AI provider owns the canonical model or dictates long-term direction.
6. **Protocol neutrality:** MCP, A2A, APIs, and future protocols are adapters around stable application/domain contracts.
7. **Explicit consent and least privilege:** integrations receive only the data and actions users authorize.
8. **Rebuildability:** indexes and derived projections should be rebuildable from authoritative retained data where practical.
9. **Evidence-driven compatibility:** support claims require real fixtures, tests, and documented limitations.
10. **No silent data movement or loss:** exclusions, transformations, uploads, retention, and deletion must be visible.
11. **Human control over AI enrichment:** derived data must be inspectable, correctable, and deletable.
12. **No forced cloud:** hosted services must not be required for core archive ownership or access.
13. **No opaque monetization of private data:** Rellune should not monetize, profile, or analyze users' private archive contents for its own business purposes.
14. **No silent scope expansion:** this vision does not override the MVP Product Definition or accepted ADRs.

## 6. Open source, trust, and operating intent

Rellune is intended to be an open-source project that users and contributors can inspect, audit, fork, and improve under its published license. Open source improves inspectability, but does not by itself prove that a distributed binary was built from reviewed source. Reproducible builds, signed releases, provenance attestations, and independent review are separate trust mechanisms.

The project's stated intent is to support maintainers' professional and business workflows without turning users' private conversation archives into a monetizable data asset. Archive-content analytics and behavioral profiling are not required business models. Any future optional AI processing, hosted feature, telemetry, sponsorship, or third-party service must have a clear purpose, disclosure, minimization, and user consent. Basic access to one's archive and the ability to export it should not be held hostage by a subscription.

Exact legal commitments must be reflected in the license, privacy notice, security documentation, and operational practices.

## 7. Business and ecosystem direction

The primary product value is user control and continuity, not selling access to private data.

Potential sustainability paths to validate include optional convenience services, paid support, hosted deployment, organization features, grants, sponsorships, or an authorized integration ecosystem. These are hypotheses, not commitments, and must not undermine privacy, open-source trust, or user ownership.

Third-party tool accounts and credentials should not be resold or shared unless the provider explicitly authorizes that model. Prefer official integrations, user-owned subscriptions, or authorized marketplace arrangements.

Technical sophistication and ecosystem breadth are not evidence of demand. Prioritize user pain, adoption, retention, and demonstrated willingness to use or support the product.

## 8. Long-term evolution

1. **Reliable archive:** trustworthy import, preservation, search, organization, export, deletion, and backup.
2. **Usable product:** accessible UI, diagnostics, multiple archives, better attachment handling, and robust user workflows.
3. **Broader interoperability:** additional provider adapters, documented formats, and authorized APIs.
4. **Personal knowledge:** traceable summaries, decisions, semantic/hybrid retrieval, knowledge projections, and context packages.
5. **Context continuity:** user-controlled memory/context bundles and scoped integrations across assistants.
6. **Extensible infrastructure:** developer interfaces, integration catalog, optional MCP adapters, self-hosting or hosted options where justified.

The sequence is a strategic hypothesis. Each phase requires evidence and explicit scope decisions.

## 9. Current boundary and non-goals

The repository is an alpha technical preview. Real sanitized ChatGPT and Grok exports must pass the documented validation gate before Rellune is described as a validated MVP.

The current MVP remains focused on a reliable local archive. It does not automatically include AI knowledge extraction or graphs, semantic search, memory synchronization, cross-provider context injection, public/remote APIs, MCP, A2A, hosted multi-tenancy, mandatory cloud storage, or automatic provider synchronization where official access is unavailable.

The Product Definition and accepted ADRs remain authoritative for implementation scope.

## 10. Strategic uncertainties

- Which user segment experiences the strongest recurring pain?
- Does archive search create repeat usage, or is project-level knowledge the stronger retention driver?
- What export fidelity is achievable for each provider?
- Which privacy guarantees can be implemented and independently verified at acceptable cost?
- Do users prefer local-only operation, user-owned backup, hosted sync, or a combination?
- Which AI-derived knowledge outputs are accurate and useful enough to justify their cost?
- Which integrations have official APIs and viable permission models?
- Is there a sustainable funding model consistent with privacy principles?

## 11. Success signals

Measure outcomes rather than feature count:

- Successful imports and proportion of source records preserved.
- Unresolved references, warnings, and data-loss rate.
- Time to find a known conversation or answer.
- Repeat archive usage and search success.
- Derived knowledge with source traceability and user acceptance.
- Successful portable exports and restore tests.
- User trust, privacy incidents, and deletion correctness.
- Integration usage with explicit consent and low permission scope.
- Contributor participation and sustainable maintenance.

Set numeric targets after baseline measurement and user research.

## 12. Document authority

- **VISION.md:** strategic intent, user value, and non-negotiable principles.
- **CAPABILITY.md:** capability taxonomy, candidate scope, status, and dependencies.
- **Product-Definition.md:** current product and MVP scope.
- **ADRs:** accepted technical decisions.
- **GitHub Issues and Project:** proposals and executable work.
- **Roadmaps and release notes:** sequencing and what actually shipped.

A vision is not a feature commitment. A capability entry is not evidence of implementation. Only tested code and release evidence establish shipped behavior.

## 13. Related documents

- [Capability Catalog](CAPABILITY.md)
- [Product Definition](Product-Definition.md)
- [Release Boundaries](Release-Boundaries.md)
- [Project Governance](../PROJECT-GOVERNANCE.md)
- [Architecture Decision Records](../decisions/)
- [Import/Export Architecture](../architecture/Import-Export-Architecture.md)
- [Interoperability Architecture](../architecture/Interoperability-Architecture.md)

---

Rellune is an independent project and is not affiliated with or endorsed by AI providers unless a separate verifiable agreement is announced.
