# Rellune — Contributor Guidelines

**Status:** Active operational policy  
**Authority:** Subordinate to the project Roles and Authority Model and applicable security/release policies.

## 1. Purpose

These guidelines apply to internal and external contributors submitting code, tests, documentation, or other improvements to Rellune. Contributions must preserve branch boundaries, privacy requirements, architecture, and reviewability.

## 2. Before starting

- Read the repository `AGENTS.md` and relevant project documentation.
- Check open issues and active work to avoid duplication.
- Confirm the target branch and contribution scope with the authorized project contact.
- Unless a task explicitly specifies otherwise, base development work on `develop`.
- Do not treat `main`, `beta`, and `alpha` as interchangeable development branches.
- Ask for governance review before broad architecture changes, dependency replacements, data-model migrations, or changes to release/security policy.
- Do not infer Maintainer or governance authority from repository access or prior contributions.

## 3. Branch and Pull Request rules

- Use a focused branch, preferably `contrib/<short-description>` or another specified naming convention.
- Do not commit directly to protected/shared branches.
- Submit changes through a Pull Request against the target branch designated by an authorized Maintainer or Project Owner.
- Keep each PR focused on one coherent purpose.
- Do not force-push or rewrite a branch after review has begun unless explicitly requested by an authorized maintainer and the impact is understood.
- Do not merge your own PR unless repository policy explicitly permits it and required approvals/checks are satisfied.
- Never publish releases or modify/delete tags as part of an ordinary contribution.
- A local merge does not authorize a remote PR merge.

## 4. Branch-purpose boundaries

- `develop`: complete development branch, including product code, tests, fixtures, documentation, and development tools.
- `alpha`: Alpha candidate code and validation scope.
- `beta`: documentation and explicitly permitted repository configuration only; no product code.
- `main`: official documentation and project information only; no product code.

Do not copy changes between these branches automatically. Promotion requires a promotion record and approval by the Project Owner or a Maintainer with explicit promotion delegation. Release channel names are not Git branch names.

## 5. Code and documentation quality

- Follow existing style, architecture, naming, and dependency conventions.
- Avoid unrelated refactoring and unnecessary dependencies.
- Add or update tests for behavior changes and bug fixes.
- Update documentation when behavior, configuration, workflows, or developer expectations change.
- If documentation/workflow changes imply a code or configuration change, identify the dependency and include the coordinated change or explain why it is out of scope.
- Preserve provider-specific source data and compatibility contracts where relevant.
- Do not invent undocumented provider behavior or claim unsupported capabilities.
- Keep changes scoped, reversible, and reviewable.

## 6. Privacy and security

Never submit real user conversation exports, private prompts, credentials, tokens, `.env` files, personal data, or unredacted logs. Use synthetic or sanitized fixtures.

Before opening a PR, inspect the complete diff and staged/untracked files for secrets, personal information, local paths, generated artifacts, and accidental data files. Report suspected security issues privately through the project's designated route rather than publishing exploit details in a public issue.

## 7. Validation and PR description

Run relevant tests, linters, formatters, and documentation checks available in the repository. State exactly what was run and what was not run.

A PR should include:
- problem and motivation;
- concise implementation summary;
- affected areas and target branch;
- tests/checks and results;
- documentation impact;
- migration, compatibility, security, and privacy considerations;
- screenshots/examples only when useful and sanitized.

Do not mark checks as passing based on assumptions. Do not include unrelated changes to make a PR appear larger or more complete.

## 8. Review and communication

Respond constructively to review feedback. Explain disagreements with evidence and trade-offs. Do not bypass requested changes, required checks, or Code Owner review.

Code Owner approval is not permission to promote branches, merge a remote PR outside repository policy, publish a release, or perform unrelated remote operations.

## 9. Authority and escalation

Contributors may request clarification from a Maintainer, but a Maintainer may decide only within their recorded delegation. Escalate governance, authority, branch-policy, or release-policy conflicts to the Project Owner. If the authorized decision-maker cannot be identified or reached, stop the affected governance-sensitive action rather than inferring permission.
