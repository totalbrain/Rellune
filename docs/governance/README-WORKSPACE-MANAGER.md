# Rellune Workspace Manager

A PowerShell utility for local Git worktree operations. It reduces routine Codex usage by using deterministic Git commands for branch/worktree inventory and comparisons.

## Requirements

- Windows PowerShell 5.1+ or PowerShell 7+
- Git installed and available as `git`
- Run from a Rellune repository worktree, or pass `-Repo <path>`

## Commands

```powershell
# List registered local worktrees
.\Rellune-Workspace-Manager.ps1 list

# Show branch and dirty/clean status for every worktree
.\Rellune-Workspace-Manager.ps1 status

# Compare two existing local branches (no remote access)
.\Rellune-Workspace-Manager.ps1 compare -Base develop -Name alpha

# Create worktrees for existing local primary branches
.\Rellune-Workspace-Manager.ps1 add-primary -Name develop
.\Rellune-Workspace-Manager.ps1 add-primary -Name alpha
.\Rellune-Workspace-Manager.ps1 add-primary -Name beta
.\Rellune-Workspace-Manager.ps1 add-primary -Name main

# Create an isolated task worktree and local branch local/bugfix-parser
.\Rellune-Workspace-Manager.ps1 add-task -Name bugfix-parser -Base develop

# List locally available release tags
.\Rellune-Workspace-Manager.ps1 releases

# Inspect a locally available tag in a detached worktree
.\Rellune-Workspace-Manager.ps1 inspect-release -Tag v0.1.0

# Remove a registered worktree (refuses dirty worktrees by default)
.\Rellune-Workspace-Manager.ps1 remove -Path ..\rellune-workspaces\tasks\bugfix-parser
```

The default workspace root is a sibling directory named `<repository>-workspaces`. Use `-Path` to override the destination for commands that create a worktree.

## Command behavior verified against the supplied script

- `list`: lists registered local worktrees.
- `status`: reports each registered worktree's branch/detached state and short Git status.
- `compare`: compares two existing local branches; it does not fetch remote refs.
- `add-primary`: accepts only `develop`, `alpha`, `beta`, or `main`; the branch must already exist locally.
- `add-task`: creates a local branch named `local/<name>` from an existing local base branch.
- `releases`: lists locally available tags.
- `inspect-release`: creates a detached worktree for an existing local tag.
- `remove`: removes a registered worktree; it does not delete the associated local branch.

## Safety and scope

- The utility is local-only. It does not perform `fetch`, `pull`, `push`, remote branch creation, GitHub API calls, PR operations, or release publication.
- Existing local branches and tags only; missing refs are not fetched or created implicitly.
- `add-primary` does not create missing primary branches.
- `add-task` creates a local branch under `local/` from an existing local base branch.
- A branch already checked out in another worktree cannot be checked out again.
- `remove` refuses a dirty worktree unless `-Force` is supplied.
- `-Force` is destructive. Before using it, inspect and independently preserve uncommitted and untracked work. Do not use it unless the user has explicitly approved removal of the identified worktree and possible loss of its contents. A command-line switch is not authorization.
- The script checks that a new worktree destination is outside the main repository directory.
- Release inspection worktrees are intended for inspection only. This is a workflow convention, not a technical read-only guarantee. Git worktrees are not inherently read-only; do not modify or commit from a release inspection worktree.
- The utility is not a branch-governance engine, merge-authorization system, GitHub administration tool, or release publisher. It does not establish whether a branch or tag is approved for release.

## Suggested layout

```text
<Rellune repository>/
<Rellune repository>-workspaces/
  develop/
  alpha/
  beta/
  main/
  tasks/
    <task-name>/
  releases/
    <tag>/
```

The four primary worktrees are long-lived local workspaces. Task worktrees are temporary. Release worktrees are inspection contexts by convention and should be removed after inspection.

## Canonical documentation location

`↺` The canonical repository path for this README must be selected after inspecting the live repository tree and duplicate copies. Do not move, delete, or overwrite existing copies until their paths, Git status, and generation/source relationships have been inventoried. Maintain one canonical source and either link to it or generate secondary copies.
