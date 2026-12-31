# Rellune — Primary Developer Guidelines

**Status:** Active operational policy  
**Authority:** Subordinate to `ROLES-RESPONSIBILITIES-AND-AUTHORITY.md`, `AUTHORITY-DELEGATION-MODEL.md`, and `RELEASE-AUTHORIZATION-POLICY.md`.

## 1. Role and authority

The Primary Developer coordinates day-to-day implementation, technical work, local development environments, and preparation of changes for review. The designation does not automatically grant Code Owner, Maintainer, Governance, repository-administration, remote-merge, or Release Authority.

A person may separately hold one or more roles, but each authority must be established under the authority register. See `ROLES-RESPONSIBILITIES-AND-AUTHORITY.md`.

## 2. Branch purpose and source of truth

- `develop`: complete, continuously evolving project reference, including product code, tests, fixtures, documentation, and development tools.
- `alpha`: Alpha candidate code and validation.
- `beta`: documentation and explicitly permitted repository configuration only; no product code.
- `main`: official documentation and project information only; no product code.

These are purpose-specific snapshots, not automatically synchronized copies. Never assume a change on one must be copied to another.

Release channels are not Git branches. A release candidate must name its exact source branch and commit SHA. `beta` and `main` are not product-code source branches under the current branch-purpose rules.

Before controlled promotion, inspect the complete diff, content classification, target branch restrictions, and validation evidence. Update reciprocal documentation, workflow, or configuration artifacts when the change makes them inaccurate; do not perform unrelated synchronization.

## 3. Local-first development and Codex efficiency

- Prefer local Git, scripts, and deterministic tools for status, branch inventory, diffs, worktree management, and test execution.
- Do not use Codex to rediscover information a concise Git command or Workspace Manager report can provide.
- Keep independent tasks in isolated local branches/worktrees when parallelism or isolation justifies it. Do not create a worktree for every trivial task.
- Before work, identify repository root, worktree path, branch, and `git status`.
- Inspect task-relevant files and tests; avoid repeated whole-repository scans and re-reading unchanged files.
- Run focused tests first, then broader checks when warranted.
- Keep runtime state (virtual environments, databases, caches, build outputs) isolated where worktrees could otherwise interfere.
- Preserve user work and inspect staged, unstaged, and untracked files before destructive operations.

## 4. Local Git operations

Within assigned task scope, the Primary Developer may perform ordinary local operations, including:
- status, log, diff, and branch/worktree inventory;
- creating local task branches and worktrees;
- editing files and running local tests;
- local commits;
- branch comparison;
- safe local merge/rebase after inspecting source/target state, uncommitted changes, and divergence.

A local merge/rebase changes local repository state only. It does not authorize pushing the result or merging a remote Pull Request.

The following require explicit approval before execution:
- discarding or overwriting user changes;
- `git clean`, destructive reset, branch deletion, or worktree removal;
- use of `remove -Force`;
- rewriting shared branch history.

Never assume that a dirty worktree is disposable. Preserve it unless the user explicitly authorizes the identified destructive action.

## 5. Remote operations and synchronization

Remote read is not remote write. Routine local development should not require GitHub access. Use local state unless remote information is genuinely needed.

| Operation | State affected | Default rule |
|---|---|---|
| Local status/log/diff | Local read | Allowed within task |
| Remote metadata read | Remote read | Only when needed and permitted |
| `fetch` | Local remote-tracking refs | Explain need and obtain approval before synchronization |
| `pull` | Local refs and potentially worktree | Explain need and obtain approval |
| `commit` | Local repository | Allowed within task scope |
| Local merge/rebase | Local repository | Allowed after state/divergence inspection |
| `push` / force-push | Remote repository | Explicit immediate approval |
| Remote PR merge | Remote repository | Explicit authorization and required checks |
| Remote branch/tag deletion | Remote repository | Explicit immediate approval |
| Release publication/modification | Shared/public release state | Valid release authorization plus execution approval |

Remote metadata inspection that does not alter local refs is distinct from `fetch` and `pull`. `fetch` changes local remote-tracking refs; `pull` may also change the current branch and worktree.

Every remote write must identify the repository, target ref/resource, operation, and intended effect. A general task request, local commit, or review approval is not publication authorization.

## 6. Controlled promotion

Branch promotion is not automatic. A promotion record must identify:
- source branch and exact source SHA;
- target branch;
- content classification and permitted target scope;
- diff/commit range;
- test and validation evidence;
- required Code Owner reviews;
- decision-maker and basis of authority;
- remote execution approval where a remote write is involved.

Only the Project Owner or a Maintainer with explicit promotion delegation may approve promotion. The person executing the remote write must separately have the necessary repository permission and immediate approval.

## 7. Workspace Manager safety

Workspace Manager is a local workspace utility. It is not a branch-governance engine, merge-authorization system, GitHub administration tool, or release publisher. It does not establish whether a branch or tag is approved for release.

It does not perform fetch, pull, push, GitHub API calls, PR operations, or release publication. Its local worktree operations do not grant permission to perform corresponding remote operations.

`remove -Force` is destructive. Before using it:
1. inspect the exact registered worktree and its status;
2. independently preserve uncommitted and untracked work;
3. obtain explicit user approval for removal of that identified worktree and possible loss of its contents;
4. verify the target path again immediately before execution.

A command-line switch is not authorization.

## 8. Security and privacy

Never add private conversation exports, credentials, access tokens, `.env` files, personal data, or sensitive user archives to tracked files, fixtures, logs, screenshots, or reports. Use synthetic or sanitized fixtures.

Inspect staged, unstaged, untracked, and generated files for secrets and personal information before committing. Do not expose secrets in terminal output or reports. Keep local-only configuration outside tracked project files unless a safe template is intended.

## 9. Definition of done

Before reporting completion, state:
- active worktree and branch;
- changed files and purpose;
- local commit/merge status;
- tests/checks actually run and results;
- whether remote state was read or changed;
- known limitations, unresolved risks, and follow-up work.

Never claim a check passed if it was not run. Never imply local work was pushed or released when it was not.
