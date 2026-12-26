# Rellune — Code Owner Policy

**Status:** Active normative policy  
**Authority:** Subordinate to the Roles and Authority Model, Delegation Model, and Release Authorization Policy.

## 1. Purpose and authority

Code Owners are accountable for the technical integrity and maintainability of assigned paths/components. They review changes within their ownership scope, identify cross-cutting risks, and protect project standards.

Code Owner status grants review authority only. It does not grant permission to bypass branch protection, required CI, repository rules, promotion approval, or release controls.

GitHub's `CODEOWNERS` file identifies ownership and can request reviews. Actual enforcement depends on repository settings, including whether Code Owner review is required.

## 2. Ownership definition

- Ownership must be explicit and path-based where practical, using the canonical `CODEOWNERS` file.
- Every owned area must have a clearly identified responsible owner or team.
- Avoid ownership assignments so broad that every change requires every owner.
- If ownership is unclear, overlapping, or unassigned, request clarification from the authorized Maintainer or Project Owner before approval.
- Keep `CODEOWNERS` synchronized with the ownership register and verify that the file is in a GitHub-recognized location.
- Changes to `CODEOWNERS` are governance-sensitive and require review of their impact.

## 3. Review responsibilities

A Code Owner evaluates:
1. Correctness and behavior, not merely style.
2. Architectural consistency and boundary violations.
3. Tests, failure handling, and regression risk.
4. Security, privacy, secrets, and sensitive-data exposure.
5. Data compatibility, migrations, and schema evolution.
6. Documentation, workflow, CI, and operational implications.
7. Dependency and licensing implications.
8. Scope, reversibility, and maintainability.
9. Branch-purpose compliance and promotion/release implications.

For documentation, discipline, or workflow changes, check whether corresponding code, CI, repository settings, or contributor instructions must change. For code changes, check whether documentation or operational procedures have become inaccurate.

## 4. Approval standards

Approve only when:
- the change is within the ownership scope or all required owners have reviewed it;
- blocking review comments are resolved;
- required CI/checks pass, or a valid, narrowly scoped exception has been authorized under `AUTHORITY-DELEGATION-MODEL.md`;
- critical security, privacy, legal, and data-integrity concerns are resolved;
- branch-specific content restrictions are respected;
- the PR description accurately reports validation, exceptions, and limitations.

A Code Owner may assess and document CI risk but cannot authorize a CI exception solely by virtue of ownership.

Use `Request changes` when a material correctness, security, compatibility, policy, or maintainability issue remains. Use comments for non-blocking suggestions. Explain blocking feedback with concrete reasoning and a suggested resolution where possible.

Do not approve based solely on familiarity with the author or urgency. Do not approve checks that have not actually run.

## 5. Branch and release governance

- `develop`: complete, continuously evolving project reference.
- `alpha`: Alpha candidate code and validation.
- `beta`: documentation and explicitly permitted repository configuration only; no product code.
- `main`: official documentation and project information only; no product code.

These are purpose-specific snapshots, not automatically synchronized branches. Code Owners do not independently promote or synchronize content between them.

Release channels are distinct from Git branches. A Code Owner review does not determine channel/source eligibility and does not authorize creating, moving, deleting, pushing, or publishing tags or GitHub Releases.

Published release tags are immutable references. A corrective release uses a new version/tag.

## 6. High-risk review and independence

The following categories are high-risk and require independent qualified review where available:
- authentication, authorization, access control, and permission changes;
- privacy, retention, deletion, export, and personal-data handling;
- database schema, migrations, backup, restore, and data-integrity behavior;
- release/build pipelines, artifact provenance, signing, and publication;
- repository permissions, branch protection, rulesets, CODEOWNERS, and required CI;
- security-sensitive dependencies and cryptographic operations;
- project-wide architecture or governance changes.

The author should not be the sole reviewer of a high-risk change. If independent review is unavailable:
1. record why it is unavailable;
2. apply additional automated and manual compensating checks;
3. document residual risks;
4. escalate to the Project Owner;
5. record an explicit proceed/hold decision by the authorized authority.

Automated tests are not equivalent to independent human review where policy requires the latter.

A Code Owner must disclose a material conflict of interest and request another reviewer when impartiality may be compromised.

## 7. Repository configuration and enforcement

This policy is not technically enforced merely because this document exists. The Project Owner or explicitly authorized repository administrator must configure GitHub branch protection/rulesets, required status checks, and Code Owner review as applicable.

Review requirements must be compatible with the actual maintainer count and must not create an impossible merge gate. Changes to `CODEOWNERS`, branch protection, rulesets, required checks, or release permissions are governance-sensitive changes.

Maintain a verification register containing:
- control name and intended policy;
- actual setting and branch/ruleset scope;
- evidence (for example, settings export or verified screenshot);
- last verification date and verifier;
- discrepancy and remediation issue.

Never claim a control is active based only on documentation or the existence of `CODEOWNERS`.

## 8. Review record

For material approvals, record:
- owned paths reviewed;
- important risks considered;
- required checks and actual results;
- unresolved limitations or authorized exceptions;
- independent-review status for high-risk changes;
- follow-up issue, if required.

Approval means the reviewed change is acceptable within the stated scope. It is not blanket approval for unrelated commits added later, remote publication, release creation, or bypassing repository controls.
