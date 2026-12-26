# Rellune — Developer Checklist

**Document type:** Engineering workflow checklist  
**Status:** Proposed; operational guidance, subject to project governance  
**Version:** 1.1.0 | **Prepared:** 2026-12-21  
**Applies to:** Project developers, including the primary developer  
**Related documents:** `ROLES-RESPONSIBILITIES-AND-AUTHORITY.md`, `CONTRIBUTOR-CHECKLIST.md`, `CODE-OWNER-CHECKLIST.md`, `RELEASE-AUTHORIZATION-CHECKLIST.md`

---

## 1. Purpose

This checklist helps developers make changes that are traceable, testable, secure, and consistent with Rellune's architecture and repository governance.

A checklist item is not permission to perform an action that requires approval under the project's authority model. In particular, completing this checklist does not independently authorize remote publication, release publication, destructive Git operations, or changes reserved for a Code Owner or Release Authority.

Apply this checklist to development work regardless of any additional role held by the person performing it. When a developer submits a change through the project's contribution or Pull Request workflow, apply the Contributor Checklist as well. Role overlap does not waive applicable controls.

### Checklist evidence and authority

For each applicable item, record one state: `PASS`, `FAIL`, `NOT_APPLICABLE` (reason required), `NOT_RUN` (reason required), or `BLOCKED` (reason required). Record evidence for `PASS` where practical. A blank item is not evidence of completion and must never be interpreted as `PASS`.

This checklist is an operational aid and does not independently grant authority. Follow current approved governance policies and repository controls. If a checklist conflicts with an approved policy, stop the affected action and escalate. Record the exact source commit, relevant evidence, decision, and authorized decision-maker. A role or approval in one authority domain does not imply authority in another.

## 2. Before starting work

- [ ] Confirm the task, user problem, expected outcome, and acceptance criteria.
- [ ] Identify whether the work is product code, tests, documentation, repository configuration, developer tooling, or release-related.
- [ ] Read the relevant product, architecture, security, and governance documentation before changing established behavior.
- [ ] Check the current branch/worktree and confirm it is the intended local workspace.
- [ ] Check `git status` and ensure existing uncommitted work is understood and protected.
- [ ] Review the relevant files and call sites; avoid broad changes based only on assumptions.
- [ ] Identify compatibility, migration, data-integrity, privacy, and security implications.
- [ ] Prefer the smallest implementation that satisfies the accepted requirement.
- [ ] For ambiguous or potentially breaking requirements, record the uncertainty and seek clarification before implementation.

## 3. While implementing

- [ ] Keep changes focused; avoid unrelated refactoring and formatting churn.
- [ ] Preserve provider-specific source data where normalization or import behavior is involved.
- [ ] Keep canonical-model changes explicit, version-aware, and traceable to source data.
- [ ] Make import and processing operations safe to retry where applicable; consider idempotency and partial failure.
- [ ] Handle malformed, missing, duplicate, and conflicting input records deliberately.
- [ ] Do not silently discard unknown provider fields or unsupported structures.
- [ ] Keep secrets, tokens, private conversation content, and personal data out of source code, fixtures, logs, screenshots, issue text, and commits.
- [ ] Use synthetic or appropriately sanitized test data.
- [ ] Apply least privilege to permissions, credentials, filesystem access, and external services.
- [ ] Add or update tests for changed behavior, edge cases, and regressions.
- [ ] Update documentation when behavior, configuration, workflows, interfaces, or operational expectations change.
- [ ] Do not claim a capability is supported unless implementation and tests demonstrate it.

## 4. Before committing

- [ ] Review the complete diff, including staged and unstaged changes.
- [ ] Confirm no unrelated, generated, local-only, or sensitive files are included.
- [ ] Check for secrets and private user data in the diff and relevant newly added files.
- [ ] Run the appropriate formatter, linter, type checks, tests, and validation commands available for the affected area.
- [ ] Record any checks that could not be run and the reason.
- [ ] Verify documentation and configuration agree with the implementation.
- [ ] Confirm tests do not depend on private archives, credentials, or machine-specific paths.
- [ ] Use a clear commit message describing the intent and scope.
- [ ] Commit only the work that belongs to the task.

### Contribution workflow overlap

When submitting work through a contribution or Pull Request workflow, also complete the applicable Contributor Checklist. This applies even when the submitter is a project Developer or holds another project role. If the Developer is also the designated Code Owner for affected paths, the applicable Code Owner review and independence requirements still apply.

## 5. Before requesting review or merging

- [ ] Confirm the change meets its acceptance criteria.
- [ ] Provide a concise summary of what changed and why.
- [ ] Describe important design choices, trade-offs, and compatibility effects.
- [ ] List tests and checks actually performed; do not imply unrun checks passed.
- [ ] Identify known limitations, follow-up work, and unresolved risks.
- [ ] Link relevant issues or decisions where available.
- [ ] Request Code Owner review when the authority model or repository policy requires it.
- [ ] Distinguish review approval, merge authorization, and release authorization. Code Owner approval does not itself authorize a merge or release.
- [ ] Do not count your own review as an independent approval. Whether an author may execute a merge is a separate repository-policy decision and does not waive required independent approvals, Code Owner reviews, or status checks.
- [ ] Do not self-approve a change where independent approval is required.
- [ ] Resolve review feedback or document why a requested change is not being made.
- [ ] Verify the final diff after review-driven changes.

## 6. Local-first Git and remote operations

- [ ] Prefer local branches and worktrees for ordinary development and inspection.
- [ ] Do not fetch or pull automatically if doing so could change local refs or working files; make synchronization intent explicit.
- [ ] Distinguish read-only remote inspection from operations that modify remote state.
- [ ] Treat `fetch` as an operation that updates local remote-tracking refs, and `pull` as an operation that may update local refs and the working tree. Explain the synchronization need and obtain approval before either operation under the current project instructions.
- [ ] Obtain explicit authorization before pushing, force-pushing, deleting remote branches, merging remote pull requests, or publishing/modifying releases.
- [ ] Never use force push or history rewriting as a routine cleanup mechanism.
- [ ] Before any destructive local operation, verify the target worktree/branch and protect uncommitted work.
- [ ] Keep local-only task branches local unless publication is explicitly approved.

## 7. Completion

- [ ] Ensure the implementation, tests, documentation, and configuration are mutually consistent.
- [ ] Record relevant decisions and known limitations in the appropriate project location.
- [ ] Leave the worktree in a clear state and report any remaining uncommitted changes.
- [ ] Provide a factual handoff: completed work, validation results, outstanding risks, and next required authority/approval.

---

### High-risk changes and independent review

Treat changes involving any of the following as high-risk: authentication, authorization, tenant isolation or access control; secrets, encryption, privacy, retention, deletion or export; schema changes, migrations, import integrity or irreversible data transformations; release controls, signing, provenance, update mechanisms or build pipelines; repository permissions, branch protection, rulesets or CI enforcement; and project-wide architecture or governance.

Obtain an independent qualified review where required by approved policy. If no independent reviewer is available, record the unavailability and any author/reviewer role overlap, apply the strongest feasible compensating checks, escalate to the authorized governance recipient, and record an explicit proceed/hold decision. Automated tests do not substitute for independent human review where policy requires it.

### Escalation record

Record the escalation category, affected component/branch/release, evidence, urgency, designated recipient role, decision and rationale, and follow-up owner. Until an escalation recipient is formally appointed, use `Project Governance Authority — appointment pending`; do not infer an individual decision-maker.

## 8. Stop and escalate conditions

Stop and seek the appropriate review or authorization if:

- A change conflicts with an approved product, architecture, security, or governance decision.
- The task requires access to real user archives, credentials, or sensitive conversation content.
- A migration, deletion, or transformation could irreversibly lose user data.
- A change affects authentication, authorization, tenant isolation, encryption, retention, or deletion behavior.
- The intended branch, release target, or approval authority is unclear.
- A remote or destructive Git action is required but has not been explicitly authorized.
