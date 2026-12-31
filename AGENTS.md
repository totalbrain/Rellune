# Rellune — Codex Local-First Workspace Rules

## 1. Operating principle

Use local Git and local tooling for routine development. Do not spend Codex context or tokens rediscovering facts that Git can report deterministically. Prefer concise command output and inspect only task-relevant files.

The repository's local Git state is the default working context. GitHub is not a mandatory control point for ordinary local work.

## 2. Primary branch roles

- `develop`: the continuously evolving, complete project reference (product code, tests, fixtures, docs, and development tooling).
- `alpha`: Alpha candidate code and its tests/validation.
- `beta`: documentation and explicitly permitted repository configuration only; no product code.
- `main`: official documentation and project information only; no product code.

These branches are intentionally distinct snapshots. Do not assume automatic synchronization. Before moving content between them, check the branch policy and explain the intended direction and affected paths.

## 3. Workspaces

Keep local workspaces for `develop`, `alpha`, `beta`, and `main` available as separate Git worktrees when the user has created them. Use short-lived task worktrees for isolated work, with local branch names such as `local/bugfix-*`, `local/feature-*`, `local/docs-*`, `local/workflow-*`, and `local/investigation-*`.

Prefer Git worktrees over clones for normal parallel tasks. Do not create a worktree for every trivial task. Never assume a path: inspect `git worktree list --porcelain` and the current working directory first.

Use `Rellune-Workspace-Manager.ps1` for deterministic local reporting and worktree operations when present. Its commands are local-only. Do not use it as a reason to run broad repository analysis.

## 4. Token- and context-efficient workflow

1. Identify the active repository root, worktree path, branch, and working-tree status with Git commands.
2. Read this file and the nearest applicable `AGENTS.md` only once per task unless its contents may have changed.
3. Determine task scope and inspect only relevant files, tests, and directly related configuration.
4. Use `git status --short`, `git diff --stat`, `git diff -- <paths>`, `git log -n`, and targeted tests before broad scans.
5. Prefer scripts and deterministic tools for branch/worktree inventory, diff summaries, file inventories, and validation.
6. Do not re-read unchanged files or re-run successful checks without a reason. Re-run checks affected by the latest changes.
7. Summarize evidence and exact commands run; never claim an unrun check passed.

## 5. Local operations

Local branch creation/switching, worktree creation, commits, comparisons, and approved local merges are normal development operations. They do not require opening GitHub.com and do not imply remote publication.

Before a local merge/rebase, inspect source and target status, branch relationship, and uncommitted changes. Do not overwrite or discard user work. Avoid rewriting history on shared branches.

## 6. Remote access and publication boundary

Remote read access is not remote write permission.

When remote information is genuinely needed, use the least expensive suitable read-only method. Do not open GitHub.com merely to perform routine local Git operations.

The following always require explicit user approval immediately before execution:
- `git push`, including pushing branches or tags;
- publishing or modifying GitHub Releases;
- remote PR merges or other remote merge operations;
- deleting remote branches or tags;
- force-push or rewriting shared remote history;
- any other GitHub write operation.

A successful local commit does not authorize a push. A successful local merge does not authorize a remote merge. A local release inspection does not authorize release publication.

Do not run `fetch` or `pull` automatically. If remote freshness is needed, explain why and ask/obtain approval before network-changing synchronization. Read-only remote inspection may be used when necessary and available, but must not be confused with publication.

## 7. Safety boundaries

Never, without explicit approval:
- reset or discard user changes;
- run `git clean`;
- delete or relocate a worktree;
- delete a local branch;
- force-push or rewrite shared history;
- merge into `main`;
- push or publish anything remotely.

Before any destructive local operation, inspect the target worktree and report uncommitted changes and unique commits. Prefer refusing over guessing.

Do not copy secrets, `.env` files, private conversation exports, personal data, credentials, or raw user archives into Git-tracked files, logs, fixtures, or reports. Sanitize test fixtures. Keep runtime databases, caches, virtual environments, and generated artifacts isolated where worktrees could otherwise share or corrupt them.

## 8. Branch-policy validation

Before a change is committed or moved between primary branches, check that its paths are permitted on the target branch. In particular, do not introduce product source/tests into `beta` or `main`. Documentation, workflows, and development discipline can affect code/configuration and vice versa; inspect those dependencies when a change requires it, but do not perform unrelated synchronization.

## 9. Release handling

Treat existing release tags as immutable references. Inspect locally available tags without fetching. Use a detached worktree for release inspection when useful. Never create, move, delete, push, or publish a release tag without explicit approval.

## 10. Required task report

For each task, report briefly:
- active worktree and branch;
- files changed;
- local commits/merges performed, if any;
- tests and checks actually run with results;
- whether remote state was accessed or changed;
- remaining risks or next action.
