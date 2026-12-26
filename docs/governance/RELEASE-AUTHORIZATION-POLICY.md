---
document_id: RELLUNE-GOV-003
title: "Rellune — Release Authorization Policy"
document_type: release-governance-policy
status: active
version: "1.0"
created: 2026-12-20
last_updated: 2026-12-20
language: en
accountable_role: Project Owner / Governance Authority
release_authority_identity: TBD
release_executor_identity: TBD
related_documents:
  - ROLES-RESPONSIBILITIES-AND-AUTHORITY.md
  - AUTHORITY-DELEGATION-MODEL.md
  - CODE-OWNER-POLICY.md
---

# Rellune — Release Authorization Policy

**Status:** Active normative policy

## 1. Purpose

This policy governs release eligibility, preparation, authorization, publication, verification, and withdrawal. A release checklist provides evidence; it does not create authority or replace this policy.

## 2. Roles and separation

- **Release Preparer:** assembles the candidate and evidence; does not approve publication merely by preparing it.
- **Release Authority:** approves or rejects a specific release candidate.
- **Release Executor:** publishes only the exact authorized candidate.
- **Code Owner:** reviews owned technical areas and records findings; does not authorize publication by virtue of ownership.
- **Maintainer:** may coordinate release work and exercise only expressly delegated powers.

The Project Owner is the default Release Authority unless a specific delegation appoints another person for the release scope. Identities must be recorded before publication.

## 3. Branch and channel distinction

A release channel (alpha, beta, stable, or another named channel) is a product distribution classification. A Git branch is a source-control reference. They are different concepts.

No mapping is implicit:
- release channel `alpha` does not automatically mean Git branch `alpha`;
- release channel `beta` does not mean Git branch `beta`;
- channel names do not override the branch-purpose policy.

Every candidate must identify its exact source branch and immutable commit SHA. The source branch must be permitted to contain the candidate's content under the branch-purpose policy. `beta` and `main` cannot be used as product-code source branches under the current branch rules.

`↺` A formal channel-to-source eligibility matrix should be added when distribution channels and CI/release environments are finalized. Until then, each release requires an explicit case-specific eligibility decision by Release Authority; no default branch/channel equivalence may be assumed.

## 4. Required release authorization record

Before publication, the Release Preparer must submit:
- product version and release channel;
- source repository, branch, and exact commit SHA;
- artifact identifiers and cryptographic hashes where available;
- changelog and user-facing release notes;
- CI and test evidence, including skipped or failed checks;
- Code Owner review results and unresolved comments;
- security, privacy, dependency, licensing, and data-migration review;
- backup/restore and rollback/withdrawal plan where relevant;
- known limitations and accepted risks;
- proposed publication targets and exact operations;
- any CI exception record and compensating controls.

Release Authority must approve or reject the exact candidate. Approval does not transfer to a different commit, artifact, version, channel, or target.

## 5. Release gates

A release MUST NOT be authorized when:
- the source branch violates branch-purpose rules;
- the source commit or artifact cannot be identified;
- required validation evidence is absent or misrepresented;
- critical security, privacy, legal, or data-integrity issues remain unresolved;
- required Code Owner reviews are missing;
- a CI exception lacks valid delegated authorization;
- publication permissions or executor identity are unclear;
- no viable recovery/withdrawal plan exists where the release can affect user data or production systems.

A valid, documented exception may address only a specifically waivable check. It cannot waive the non-waivable controls defined in `AUTHORITY-DELEGATION-MODEL.md`.

## 6. Decision

The Release Authority records one of:
- **Approved:** exact candidate and publication scope authorized;
- **Rejected:** candidate is not authorized;
- **On hold:** further evidence or remediation is required.

The decision record must include authority identity, basis of authority, timestamp, candidate identity, conditions, and evidence references.

Approval is not a general permission to publish future commits or modify tags.

## 7. Publication and execution

The Release Executor must:
1. verify the authorization record and delegated execution scope;
2. verify that the source SHA and artifact match the approved candidate;
3. verify the destination and exact publication operations;
4. stop if any value differs or any gate is no longer satisfied;
5. perform only the approved operations;
6. record resulting tags, release identifiers, artifact hashes, timestamps, and publication output.

Creating, moving, deleting, or pushing tags and creating/modifying GitHub Releases are remote writes and require the specific authorization described here and immediate execution approval where the operation policy requires it.

Published release tags are immutable. Corrections must use a new version/tag and a documented corrective release; do not move an existing published tag.

## 8. Withdrawal, rollback, and incident handling

If a published release is materially defective or unsafe:
- notify the Project Owner and Release Authority;
- assess user/data impact and preservation requirements;
- suspend further distribution where technically possible;
- publish a corrective release or withdrawal notice as authorized;
- preserve evidence and record the incident;
- do not rewrite or silently replace an immutable published tag.

Rollback of deployed systems is a separate operational action and requires the applicable deployment authority.

## 9. Records

Retain the authorization decision, evidence, exceptions, execution result, artifact identifiers, and any withdrawal/corrective action in the release record. Never include secrets or real user conversation exports in release evidence.

## 10. Review hint

`↺` Review the release-channel catalogue, source eligibility matrix, signing/provenance requirements, and withdrawal mechanics when release infrastructure is selected. This hint does not suspend any gate in this policy.
