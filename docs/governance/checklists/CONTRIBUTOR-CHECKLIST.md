# Rellune — Contributor Checklist

**Document type:** Contribution workflow checklist  
**Status:** Proposed; contribution requirements subject to project governance  
**Version:** 1.1.0 | **Prepared:** 2026-12-21  
**Applies to:** Anyone submitting a change through the project's contribution workflow, including people who also hold Developer or other project roles. Code Owner review duties remain separately applicable when the submitter is the designated Code Owner.  
**Related documents:** `ROLES-RESPONSIBILITIES-AND-AUTHORITY.md`, `DEVELOPER-CHECKLIST.md`, `CODE-OWNER-CHECKLIST.md`

---

## 1. Purpose

This checklist gives contributors a predictable path for proposing changes to Rellune. It is intended to make contributions reviewable and safe without requiring contributors to know every internal project detail.

Apply this checklist whenever a person contributes a change through the contribution workflow, regardless of any additional project role they may hold. Additional role-specific requirements remain applicable. A person acting as the designated Code Owner for affected paths must also satisfy the applicable Code Owner review and independence requirements.

### Checklist evidence and authority

For each applicable item, record one state: `PASS`, `FAIL`, `NOT_APPLICABLE` (reason required), `NOT_RUN` (reason required), or `BLOCKED` (reason required). Record evidence for `PASS` where practical. A blank item is not evidence of completion and must never be interpreted as `PASS`.

This checklist is an operational aid and does not independently grant authority. Follow current approved governance policies and repository controls. If a checklist conflicts with an approved policy, stop the affected action and escalate. Record the exact source commit, relevant evidence, decision, and authorized decision-maker. A role or approval in one authority domain does not imply authority in another.

## 2. Before contributing

- [ ] Read the project's README, contribution instructions, Code of Conduct (if present), and relevant documentation.
- [ ] Check existing issues, discussions, and pull requests for duplicate or conflicting work.
- [ ] Confirm the proposed change is within the project's scope and current direction.
- [ ] For substantial changes, open a discussion or issue before investing in implementation.
- [ ] Explain the problem and expected user benefit, not only the proposed technical solution.
- [ ] Identify whether the change affects product behavior, data formats, security, privacy, compatibility, or repository workflows.
- [ ] Do not assume that a proposal is accepted merely because an issue or pull request is open.

## 3. While working

- [ ] Work from the documented contribution base and follow repository branch/worktree guidance.
- [ ] Keep the change focused and avoid unrelated modifications.
- [ ] Follow established style, naming, architecture, and test conventions.
- [ ] Preserve original provider data and unknown fields in import/normalization work unless an approved decision explicitly says otherwise.
- [ ] Add or update tests for behavior introduced or changed.
- [ ] Update documentation when the contribution changes user-visible behavior, configuration, supported formats, or workflows.
- [ ] Use synthetic or sanitized data only.
- [ ] Never commit credentials, access tokens, private conversations, personal data, or confidential material.
- [ ] Do not add dependencies without explaining their purpose, maintenance status, licensing, and operational impact.
- [ ] Do not broaden scope without communicating the reason and impact.

## 4. Before submitting a pull request

- [ ] Confirm the contribution addresses the agreed problem.
- [ ] Review the full diff for unrelated files, accidental deletions, generated artifacts, and sensitive information.
- [ ] Run relevant tests and checks locally.
- [ ] Clearly state which checks passed, failed, or were not run.
- [ ] Include a concise summary, motivation, implementation notes, and testing evidence.
- [ ] Describe breaking changes, data migrations, security/privacy implications, and compatibility impact.
- [ ] Link the relevant issue or design discussion.
- [ ] Add screenshots or examples only when useful and ensure they contain no private information.
- [ ] Mark incomplete work as draft rather than presenting it as ready for merge.
- [ ] Do not count your own review as an independent approval.
- [ ] Whether an author may execute a merge is a separate repository-policy decision. Any permission to merge does not waive required independent approvals, Code Owner reviews, or status checks.
- [ ] Do not merge your own pull request unless the project's authority model and repository policy explicitly grant that permission for the specific change.

## 5. During review

- [ ] Respond respectfully and address review comments with evidence.
- [ ] Ask for clarification when feedback is ambiguous.
- [ ] Explain disagreements technically and constructively.
- [ ] Push follow-up commits that remain within the agreed scope.
- [ ] Re-run relevant checks after making changes.
- [ ] Notify reviewers when the diff changes materially.
- [ ] Do not bypass required review, checks, or branch rules.

## 6. After acceptance

- [ ] Confirm the final merged result reflects the reviewed change.
- [ ] Help clarify behavior or documentation if follow-up questions arise.
- [ ] Report regressions or problems discovered after merge.
- [ ] Do not represent an unmerged proposal as an officially supported Rellune capability.

## 7. Decision and approval boundaries

Review approval, Code Owner approval, merge authorization, and release authorization are separate decisions. Approval under this checklist applies only to the decision explicitly named in the record. None implies another unless an approved governance policy expressly delegates the relevant authority.

When an exception is proposed, do not self-authorize it. Record the named check/process requirement, affected commit and scope, reason, risk, compensating controls, expiry or one-time scope, and the authority requested. A routine process exception must not be treated as permission to waive unresolved critical security, privacy, legal, or data-integrity obligations.

## 8. Contributor boundaries

Contributors may propose improvements and implement changes within the project's contribution rules. Unless separately authorized, contributors do not have authority to:

- Approve or redefine project-wide architecture, governance, security, or release policy.
- Override Code Owner review requirements or required CI checks.
- Publish releases, modify release tags, or make release announcements on behalf of the project.
- Perform destructive remote Git operations or change repository access/security settings.
- Access, request, or publish real user conversation archives or credentials.

---

## 9. Stop and ask before proceeding

- [ ] The task appears to conflict with an existing project decision.
- [ ] Required behavior or acceptance criteria are unclear.
- [ ] The change could cause data loss or weaken privacy/security.
- [ ] The work requires access to secrets or real user data.
- [ ] You need permissions or authority beyond those granted to you.
