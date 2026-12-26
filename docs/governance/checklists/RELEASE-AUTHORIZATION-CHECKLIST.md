# Rellune — Release Authorization Checklist

**Document type:** Release governance and authorization checklist  
**Status:** Proposed; release gates and authority require project approval  
**Version:** 1.1.0 | **Prepared:** 2026-12-21  
**Applies to:** Release Authority, release managers, and developers preparing a release  
**Related documents:** `ROLES-RESPONSIBILITIES-AND-AUTHORITY.md`, `DEVELOPER-CHECKLIST.md`, `CONTRIBUTOR-CHECKLIST.md`, `CODE-OWNER-CHECKLIST.md`, `RELEASE-AUTHORIZATION-POLICY.md` (planned; not yet approved)

---

## 1. Purpose

This checklist establishes a deliberate authorization gate before a Rellune release is created or published. It is intended to reduce accidental publication, incomplete releases, private-data leakage, and mismatch between source code, artifacts, and release notes.

Completing technical checks does not itself authorize publication. The designated Release Authority must explicitly approve the release according to the project's governance model. The identity, appointment, delegation, and relationship between release preparation, authorization, and execution remain subject to explicit governance decisions; do not infer them from a job title.

### Checklist evidence and authority

For each applicable item, record one state: `PASS`, `FAIL`, `NOT_APPLICABLE` (reason required), `NOT_RUN` (reason required), or `BLOCKED` (reason required). Record evidence for `PASS` where practical. A blank item is not evidence of completion and must never be interpreted as `PASS`.

This checklist is an operational aid and does not independently grant authority. Follow current approved governance policies and repository controls. If a checklist conflicts with an approved policy, stop the affected action and escalate. Record the exact source commit, relevant evidence, decision, and authorized decision-maker. A role or approval in one authority domain does not imply authority in another.

## 2. Release proposal

- [ ] Identify the release type and intended channel (for example: alpha, beta, stable, or another explicitly defined channel).
- [ ] Confirm the target version and applicable versioning convention.
- [ ] Identify the exact source branch and commit SHA.
- [ ] Confirm the source commit is the intended, reviewed state.
- [ ] Confirm the release scope and included changes.
- [ ] Review changes since the previous relevant release/tag.
- [ ] Identify known issues, limitations, and deferred work.
- [ ] Confirm that the release channel and target are consistent with repository branch policy.
- [ ] Treat the release channel (for example, alpha, beta, or stable) as a release classification, not a Git branch name. Record and validate the source branch independently.
- [ ] Confirm source-branch eligibility against an approved release-source matrix. Until that matrix is approved, source eligibility is pending and must not be inferred from matching channel/branch names.
- [ ] Prepare release notes that distinguish user-visible changes, fixes, known issues, and breaking changes.

### Release source eligibility

The following matrix is intentionally unresolved pending approval of `RELEASE-AUTHORIZATION-POLICY.md`. Do not infer a mapping between release channel and Git branch.

| Channel/type | Permitted source branch | Required validation | Authority |
|---|---|---|---|
| Alpha | Pending governance decision | Pending | Release Authority (appointment pending) |
| Beta | Pending governance decision; must not be interpreted as Git branch `beta` | Pending | Release Authority (appointment pending) |
| Stable | Pending governance decision | Pending | Release Authority (appointment pending) |

## 3. Source and quality gates

- [ ] Confirm the intended commit is present on the expected branch.
- [ ] Confirm required pull requests and reviews have been completed.
- [ ] Confirm required CI workflows passed for the exact release commit.
- [ ] Confirm tests, packaging, and build steps completed successfully.
- [ ] Confirm supported installation or upgrade paths have been checked where applicable.
- [ ] Confirm version metadata is consistent across relevant files and artifacts.
- [ ] Confirm no unreviewed local changes are included in the release source.
- [ ] Record any skipped checks, failures, or accepted exceptions; do not describe them as passed.
- [ ] Verify each accepted exception is documented, bounded, and approved by a person with explicit delegated authority. The Code Owner may assess and record risk but does not thereby gain exception-approval authority.
- [ ] Confirm that no accepted routine CI/process exception waives unresolved critical security, privacy, legal, or data-integrity obligations.
- [ ] Confirm known critical or release-blocking defects are resolved or formally accepted by the authorized decision-maker.

## 4. Security, privacy, and licensing gates

- [ ] Inspect the release diff and generated artifacts for credentials, tokens, private conversation content, personal data, and confidential material.
- [ ] Confirm test fixtures and sample archives are synthetic or appropriately sanitized.
- [ ] Review dependency changes and relevant vulnerability findings.
- [ ] Confirm third-party licenses and notices are included or updated where required.
- [ ] Check that release artifacts do not contain unintended local files, logs, caches, or development-only data.
- [ ] Confirm signing, checksums, provenance, or reproducible-build evidence are provided when required by the project's release policy.
- [ ] Confirm no user archive or private dataset is redistributed without a documented legal basis and explicit authorization.

## 5. Artifact verification

- [ ] Build artifacts from the approved source commit using the documented process.
- [ ] Record artifact names, versions, and cryptographic hashes.
- [ ] Verify that each artifact can be installed, opened, or used as intended.
- [ ] Verify that published source references point to the exact approved commit/tag.
- [ ] Confirm release notes match the actual artifact contents.
- [ ] Confirm the release does not claim unsupported or unverified capabilities.
- [ ] Store build and validation evidence in the designated project location.

## 6. Authorization decision

The Release Authority must verify and record:

- [ ] Exact version and release channel.
- [ ] Exact source commit SHA and target repository.
- [ ] Exact source branch, separately from the release channel.
- [ ] Artifact list and hashes, if artifacts are produced.
- [ ] CI/test evidence and any accepted exceptions.
- [ ] Security/privacy/licensing review status.
- [ ] Release notes and known issues.
- [ ] Rollback, withdrawal, or superseding-release plan appropriate to the release type.
- [ ] Identity of the approving authority and approval date.

**Decision:**

- [ ] **Authorized** — release may proceed within the approved scope.
- [ ] **Rejected** — release must not proceed.
- [ ] **On hold** — specified conditions must be satisfied before reconsideration.

An approval is limited to the exact version, source commit, channel, and artifacts reviewed. Material changes require renewed authorization. Review approval, Code Owner approval, merge authorization, and release authorization are separate decisions; none implies another unless an approved governance policy expressly delegates the relevant authority.

### Authorization and execution separation

Release preparation, recommendation, final authorization, and publication execution are distinct functions. The person or automation identity that executes publication must be permitted to do so under approved governance and must publish only after valid authorization. Execution permission does not confer authority to approve a release. The relevant appointments and delegations remain pending until explicitly recorded.

## 7. Publication controls

Only after explicit authorization:

- [ ] Confirm the destination and publication settings.
- [ ] Publish the approved tag/release/artifacts without changing the approved source.
- [ ] Do not force-move or overwrite an existing release tag unless an explicit exceptional procedure authorizes it.
- [ ] Verify the published release points to the approved commit.
- [ ] Verify uploaded artifacts and checksums match the approved records.
- [ ] Confirm release visibility and notes are correct.
- [ ] Record the publication URL and timestamp.
- [ ] Notify the intended audience using approved release notes.

## 8. Post-release

- [ ] Monitor CI, issue reports, and relevant operational signals.
- [ ] Triage regressions and security/privacy reports promptly.
- [ ] Ensure the designated Release Authority or an explicitly authorized delegate oversees incident decisions, rollback/withdrawal decisions, and release-record closure.
- [ ] Decide whether rollback, withdrawal, hotfix, or a follow-up release is needed.
- [ ] Record incidents and corrective actions.
- [ ] Preserve release evidence, approval records, and artifact hashes.
- [ ] Update release status and documentation where appropriate.

## 9. Stop-publication conditions

Do not publish if any of the following applies:

- The source commit, source branch, release channel, or target is ambiguous.
- Source-branch eligibility has not been established under an approved release-source matrix.
- Required CI, review, or authorization is missing.
- The artifact cannot be tied to the approved source commit.
- Sensitive or private data may be present in source or artifacts.
- A critical security, privacy, data-loss, or integrity issue remains unresolved.
- Release notes materially misrepresent the product.
- The release would violate branch policy, licensing obligations, or an applicable project decision.
- Approval was given for a different commit, version, channel, or artifact set.

---

## 10. Release record template

Use this compact record in the release issue, pull request, or designated release log. Record the full commit SHA and immutable artifact digests; a branch name alone is insufficient because a branch can move after review. If the source SHA or artifact digest changes after approval, revalidate and obtain renewed authorization.

Use this compact record in the release issue, pull request, or designated release log:

| Field | Record |
|---|---|
| Repository identity / target | |
| Version / release channel | |
| Source branch | |
| Source commit SHA (full) | |
| Source branch | |
| Source commit SHA | |
| Release notes reference | |
| CI / test evidence | |
| Build workflow / run identifier | |
| Artifact names and cryptographic digests | |
| Signing / provenance evidence (if required) | |
| Security / privacy / licensing review | |
| Known issues / accepted exceptions | |
| Release Authority / delegation evidence | |
| Release Executor | |
| Decision and date | |
| Publication URL and timestamp | |
| Post-release owner / monitoring record | |

## 11. Escalation and pending governance

Record the escalation category, affected component/branch/release, evidence, urgency, designated recipient role, decision and rationale, and follow-up owner. Until an escalation recipient is formally appointed, use `Project Governance Authority — appointment pending`; do not infer an individual decision-maker.

The following decisions remain pending and must not be silently filled by this checklist:
- Appointment of the Project Owner / Governance Authority.
- Definition and delegation limits for Maintainers, including CI/process exception powers.
- Appointment of Release Authority and definition of Release Executor.
- Approval of the release channel/source-branch eligibility matrix.
- Definition of escalation recipients and response process.

This checklist does not itself appoint an authority, approve a release policy, or authorize publication.
