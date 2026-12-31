# Rellune — Code Owner Checklist

**Document type:** Code ownership and review checklist  
**Status:** Proposed; approval authority defined by project governance  
**Version:** 1.1.0 | **Prepared:** 2026-12-21  
**Applies to:** Designated Code Owners and authorized reviewers  
**Related documents:** `ROLES-RESPONSIBILITIES-AND-AUTHORITY.md`, `DEVELOPER-CHECKLIST.md`, `CONTRIBUTOR-CHECKLIST.md`, `RELEASE-AUTHORIZATION-CHECKLIST.md`

---

## 1. Purpose and authority boundary

This checklist supports consistent review of changes to paths or technical domains assigned to a Code Owner.

Code ownership is a review and stewardship responsibility. It does not automatically grant unilateral authority over every project-wide product, governance, security, or release decision. Apply the project's Roles, Responsibilities & Authority Model and escalate decisions outside the Code Owner's assigned scope.

### Checklist evidence and authority

For each applicable item, record one state: `PASS`, `FAIL`, `NOT_APPLICABLE` (reason required), `NOT_RUN` (reason required), or `BLOCKED` (reason required). Record evidence for `PASS` where practical. A blank item is not evidence of completion and must never be interpreted as `PASS`.

This checklist is an operational aid and does not independently grant authority. Follow current approved governance policies and repository controls. If a checklist conflicts with an approved policy, stop the affected action and escalate. Record the exact source commit, relevant evidence, decision, and authorized decision-maker. A role or approval in one authority domain does not imply authority in another.

## 2. Before reviewing

- [ ] Confirm the change touches paths or domains within your ownership scope, or that you are otherwise authorized to review it.
- [ ] Understand the problem, acceptance criteria, and intended user impact.
- [ ] Read the complete pull request description and inspect the complete diff.
- [ ] Check whether the change conflicts with existing decisions, documented interfaces, or supported behavior.
- [ ] Confirm required CI checks and independent reviews are present.
- [ ] Identify whether specialist review is needed (security, privacy, data model, import/export, licensing, or release).

## 3. Technical review

- [ ] Assess correctness, maintainability, readability, and consistency with project architecture.
- [ ] Check error handling, boundary conditions, malformed input, and partial failure behavior.
- [ ] For import pipelines, assess idempotency, retry safety, duplicate detection, and large-archive behavior.
- [ ] For canonical-model changes, assess traceability to source records, schema evolution, and preservation of provider-specific fields.
- [ ] Check API and data-format compatibility, including migration and rollback implications.
- [ ] Verify tests cover expected behavior, edge cases, and regressions.
- [ ] Check that tests are deterministic and do not rely on private data or developer-specific environments.
- [ ] Review dependency additions and changes for necessity, maintenance, licensing, and supply-chain risk.
- [ ] Confirm documentation accurately describes the implemented behavior and limitations.

## 4. Security and privacy review

- [ ] Check that secrets, tokens, private conversation content, and personal data are not exposed in code, fixtures, logs, telemetry, screenshots, or documentation.
- [ ] Assess data minimization and whether sensitive data is processed only when necessary.
- [ ] Review authentication, authorization, tenant isolation, and least-privilege boundaries where relevant.
- [ ] Review encryption and key-handling implications where relevant.
- [ ] Check retention, deletion, export, and backup behavior for user-data implications.
- [ ] Consider prompt injection and untrusted content risks when imported conversations or attachments are processed by AI components.
- [ ] Verify external AI/API processing is explicit and does not silently transmit user archives.
- [ ] Request specialist review when risk exceeds your expertise or authority.

## 5. Governance and documentation review

- [ ] Confirm the change belongs on the proposed target branch under the current branch-purpose policy.
- [ ] Confirm required approvals are from authorized roles.
- [ ] Check whether the change requires updates to architecture, product, security, contribution, workflow, or release documentation.
- [ ] Ensure documentation changes are reviewed as operational changes when they alter developer behavior, permissions, workflows, or release controls.
- [ ] Identify contradictions between the pull request and authoritative project documents.
- [ ] Confirm generated or derived documentation is not being treated as authoritative unless the project says so.
- [ ] Ensure decisions and exceptions are recorded in the appropriate location.

## 6. High-risk review and independence

Treat changes involving any of the following as high-risk:
- Authentication, authorization, tenant isolation, or access control.
- Secrets, encryption, privacy, retention, deletion, or export.
- Schema changes, migrations, import integrity, or irreversible data transformations.
- Release controls, signing, provenance, update mechanisms, or build pipelines.
- Repository permissions, branch protection, rulesets, or CI enforcement.
- Project-wide architecture or governance.

Require independent qualified review where available and where required by approved policy, especially when the author is also the designated Code Owner. An author must not count their own review as an independent approval.

If an independent reviewer is unavailable, record the unavailability and author/reviewer role overlap; apply the strongest feasible compensating checks; escalate to the authorized governance recipient; and record an explicit proceed/hold decision. Do not claim independent review occurred. Automated tests are not equivalent to independent human review where policy requires the latter.

## 7. CI and process exceptions

The Code Owner identifies the failed or unavailable check, assesses its impact, and records whether it blocks review. The Code Owner does not acquire exception-approval authority merely by owning the affected paths.

A Maintainer may approve an exception only within powers explicitly delegated under approved governance. Until the relevant authority and delegation are defined, treat the exception as unauthorized and escalate. Any exception record must include the check name and run/commit; reason; risk and affected scope; compensating controls; expiry or one-time scope; approving person and evidence of delegated authority; timestamp; and whether it affects review, merge, or release.

A routine CI/process exception must not waive unresolved critical security, privacy, legal, or data-integrity obligations. Approval of an exception does not itself authorize merge or release.

## 8. Review decision

Choose and communicate one clear outcome:

- [ ] **Approve** — the change meets requirements and no blocking issue remains.
- [ ] **Request changes** — specific blocking issues must be resolved.
- [ ] **Comment / discuss** — clarification or non-blocking improvements are needed.
- [ ] **Escalate** — the decision is outside the Code Owner's authority or requires specialist/project-level approval.

Before approving:

- [ ] Confirm all blocking comments are resolved.
- [ ] Confirm the final diff has been reviewed after material updates.
- [ ] Confirm required CI checks are successful for the exact reviewed commit.
- [ ] If any check failed or was unavailable, verify that a valid, in-scope exception was authorized and recorded by a person with explicit delegated authority. Do not treat an informal waiver as valid.
- [ ] State any accepted limitations or follow-up work explicitly.
- [ ] Do not approve based solely on a summary when the underlying diff has not been inspected.

## 9. After merge

- [ ] Verify the merge result and target branch are correct.
- [ ] Confirm required documentation and follow-up issues are recorded.
- [ ] Watch for regressions in owned areas.
- [ ] If the change introduces a serious defect or security/privacy concern, use the project's incident and rollback procedures.
- [ ] Verify the merge result against the reviewed change and record follow-up issues.
- [ ] Do not independently publish a release unless separately authorized as Release Authority. Code Owner approval is not release authorization.

## 10. Escalation and decision record

Record the escalation category, affected component/branch/release, evidence, urgency, designated recipient role, decision and rationale, and follow-up owner. Until an escalation recipient is formally appointed, use `Project Governance Authority — appointment pending`; do not infer an individual decision-maker.

Review approval, merge authorization, and release authorization must be recorded separately. A Code Owner approval applies only to the review scope and does not authorize a merge or release.

## 11. Escalation triggers

Escalate rather than making an unauthorized unilateral decision when a change:

- Alters project-wide architecture, product direction, governance, or security policy.
- Introduces material privacy, legal, licensing, or data-protection risk.
- Requires a breaking data migration or could irreversibly lose user data.
- Changes release criteria, versioning policy, signing, provenance, or publication controls.
- Conflicts with a decision made by the designated governance authority.
- Requires remote repository administration or destructive Git operations outside your granted permissions.
