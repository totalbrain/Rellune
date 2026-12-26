# Rellune — Technical Debt Register

**Version:** 0.1  
**Date:** 2026-12-26  
**Status:** Initial baseline — pending repository validation  
**Evidence basis:** Project #12 Discovery v2.6 and Project #12 Audit & Reconciliation snapshot.

## 1. Purpose and scope

This register tracks technical and project-management debt candidates for Rellune. It is an initial inventory, not a declaration that every candidate is an implementation defect.

### Evidence statuses

- **Confirmed** — directly supported by the available Project #12 snapshot or audit.
- **Candidate** — plausible risk requiring repository or workflow inspection.
- **Unverified** — evidence is insufficient to confirm or reject.
- **Resolved** — remediation has been completed and verified with recorded evidence.

A status of Confirmed applies only to the documented condition; it does not imply that a proposed remediation has been approved or implemented.

## 2. Project-management and tracking debt

| ID | Item | Initial evidence status | Initial priority | Validation / follow-up |
|---|---|---:|---:|---|
| TD-01 | Overlap between built-in `Status` and custom `Workflow Status` | Confirmed | High | Define the authoritative workflow field and an explicit mapping. |
| TD-02 | Duplicate `Priority` representations (select field and text field) | Confirmed | High | Select one canonical field; define migration/mapping for existing values. |
| TD-03 | Unclear semantics of `Due Date` versus `Target Date` | Confirmed | Medium | Define distinct meanings and update usage guidance. |
| TD-04 | Ambiguous built-in `Milestone` versus custom `Milestone / Gate` | Confirmed | Medium | Define release milestone versus project gate semantics. |
| TD-05 | Potential drift between manual `Blocked By (Issue #)` values and Dependency Register | Candidate | Medium | Reconcile every item against the register; do not infer native blocking links from text. |
| TD-06 | Insufficient inputs for defensible Critical Path Method (CPM) calculation | Confirmed | Medium | Collect durations, capacity, calendar, approved blocking edges, progress and estimates. |
| TD-07 | Conflicting schedule/sequence information for Issue #3 | Confirmed | High | Re-read authoritative item history and approve one baseline; do not silently select a date. |
| TD-08 | Conflicting dates for Issue #13 | Confirmed | High | Reconcile Project dates with the MVP decision target and record the approved baseline. |
| TD-09 | Native GitHub dependency relationships versus text-only dependency fields | Unverified | Medium | Inspect actual native relationships and compare with the register. |
| TD-10 | Completeness and quality of `Acceptance Evidence` | Unverified | Medium | Audit all relevant Project items and linked issues/PRs. |
| TD-11 | Completeness and consistency of `Release Gate` | Unverified | Medium | Audit release-gate definitions and evidence. |
| TD-12 | Automated consistency checks for Project fields | Unverified | Low | Inspect existing automation before proposing new checks. |
| TD-13 | Full reconciliation of all 25 Project items with repository issues, PRs and Dependency Register | Unverified | High | Complete item-by-item reconciliation using the raw discovery payloads. |
| TD-14 | Reliability of effort estimates | Unverified | Medium | Compare estimates with actual effort and define estimation conventions. |

## 3. Engineering and architecture debt candidates

The Project #12 discovery snapshot does not establish whether the following controls or capabilities are implemented. They remain candidates until repository inspection and tests provide evidence.

| ID | Candidate | Initial status | Initial priority | Evidence required |
|---|---|---:|---:|---|
| TD-15 | Provider-independent Canonical Data Model | Candidate | High | Models, mapping code, contract tests and provider coverage. |
| TD-16 | Preservation of original/raw provider data and traceability | Candidate | High | Import pipeline, persisted raw payloads, provenance and round-trip tests. |
| TD-17 | Import reliability, incremental processing and idempotency | Candidate | High | Retry logic, deduplication keys, checkpoints and failure/replay tests. |
| TD-18 | Schema evolution and backward compatibility | Candidate | High | Versioning strategy, migrations and compatibility tests. |
| TD-19 | Persistence integrity and transaction boundaries | Candidate | High | Storage implementation, transaction handling and integrity tests. |
| TD-20 | Search/indexing consistency and rebuild strategy | Candidate | Medium | Index lifecycle, update/delete propagation and rebuild tests. |
| TD-21 | Security controls: encryption, tenant isolation and access control | Candidate | Critical | Threat model, authorization boundaries, encryption configuration and security tests. |
| TD-22 | Provider-specific and integration test coverage | Candidate | High | Test inventory, fixtures and CI execution evidence. |
| TD-23 | Backup and restore reliability | Candidate | High | Backup/restore implementation and verified recovery exercises. |
| TD-24 | Observability, structured logging and auditability | Candidate | Medium | Logging policy, redaction, diagnostics and audit trail inspection. |

## 4. Register management rules

1. Do not promote a Candidate or Unverified item to Confirmed without direct evidence.
2. Each confirmed item should record the affected component, reproducible evidence, impact, owner, remediation, acceptance criteria and verification result.
3. Security and privacy findings must follow the repository's security-reporting process. Never place real conversation exports, credentials, tokens or personal data in public issues.
4. Mark an item Resolved only after the remediation is verified; record the test, review, commit or other evidence.
5. Keep project-management debt separate from engineering debt.
6. Treat initial priorities as triage estimates, not approved scheduling commitments.
7. Do not convert Proposed dependency relationships into blocking dependencies without explicit review and approval.
8. Do not calculate CPM until the required schedule and capacity inputs are available.

## 5. Next actions

| Action | Expected result |
|---|---|
| Project-management debt audit (TD-01–TD-14) | Item-by-item confirmation, rejection or refinement. |
| Repository technical-debt discovery (TD-15–TD-24) | Evidence-backed engineering findings. |
| Evidence review | Update statuses and attach reproducible evidence. |
| Consolidation | Remove duplicates and map related findings. |
| Remediation planning | Approved owners, scope, effort, dependencies and acceptance evidence. |

## 6. Limitations of this baseline

- The repository implementation has not been audited as part of this baseline.
- Engineering candidates are not confirmed defects.
- The full item-by-item Project #12 reconciliation remains outstanding.
- The snapshot does not establish that a documented dependency has been implemented or that a validation run has passed.
- No GitHub Project field values, dependency links or release gates are changed by this document.

**Baseline conclusion:** This register provides an initial, evidence-labelled inventory. Repository inspection and Project #12 reconciliation are required before treating the candidates as verified technical debt or scheduling remediation.
