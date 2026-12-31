# AGENTS.md — Governance and Authority Insert

> Integration fragment only. This is not a replacement for the repository's canonical `AGENTS.md`. Merge it into the existing file after reviewing its current instructions and resolving duplicate or conflicting wording.

## Governance authority and precedence

This file provides operational instructions for AI coding agents. It does not grant human governance authority, appoint a Project Owner or Maintainer, change the approved role/authority model, or override repository permissions, branch protection, required reviews, CI, or release controls.

Follow these normative documents where applicable:

1. `ROLES-RESPONSIBILITIES-AND-AUTHORITY.md`
2. `AUTHORITY-DELEGATION-MODEL.md`
3. `RELEASE-AUTHORIZATION-POLICY.md`
4. `DEVELOPER-GUIDELINES.md`
5. `CONTRIBUTOR-GUIDELINES.md`
6. `CODE-OWNER-POLICY.md`

If instructions conflict with a normative governance policy or repository-enforced control, stop the affected operation and escalate to the authorized human decision-maker. Do not infer authorization from a general task request when a separate explicit approval is required.

## Operation boundaries

- Local commits and safe local merges do not authorize remote push or remote Pull Request merge.
- `fetch` and `pull` change local refs and potentially the working tree; explain the need and obtain approval before synchronization.
- Remote writes, force-pushes, remote ref deletion, PR merges, and release publication require the specific authorization defined by governance policy and any required immediate execution approval.
- Do not use destructive reset, `git clean`, branch deletion, worktree removal, or Workspace Manager `remove -Force` without explicit approval for the identified target and potential data loss.
- Do not treat Code Owner approval as promotion or release authorization.
- Do not infer release channel from a Git branch with the same name.
- Never claim that GitHub enforcement is active without verifying the live repository settings.

## AI agent responsibilities

Inspect the active worktree, branch, and Git status before modifying files. Preserve user changes, inspect staged/unstaged/untracked files, run relevant validation, and report exactly what changed and which checks actually ran. Do not claim remote publication or release completion unless it was explicitly authorized and verified.
