# Rellune project status

**Snapshot date:** 2026-12-17  
**Project board:** [RellunePrj](https://github.com/users/totalbrain/projects/12)  
**Repository:** [totalbrain/rellune](https://github.com/totalbrain/rellune)

## Current truth

Rellune is an **alpha technical preview**, not a validated MVP. The local
runtime, CLI, synthetic integration coverage, GitHub governance, and release
automation are in place. MVP readiness still depends on representative,
sanitized ChatGPT and Grok exports passing the real-export gate in
[Issue #13](https://github.com/totalbrain/rellune/issues/13).

## Verified progress

| Area | Status | Evidence |
| --- | --- | --- |
| Local importer, SQLite persistence, search, browse, export, backup/restore, migration, retention | Complete for the alpha preview | Stage 7 implementation and release checklist |
| Synthetic integration coverage | Complete for the current preview | 15 local tests pass |
| ChatGPT export forensics and mapping | In progress / improved | `e8d573a`, `fa6535d` |
| Provider-neutral virtual adapter | Complete for development baseline | `6494092`, ADR-008 |
| CI across supported Python versions | Passing | CI runs for `fa6535d` are successful |
| Branch synchronization | Complete | `main`, `develop`, `alpha`, and `beta` point to `fa6535d` |
| Public project governance | Complete | RellunePrj, milestones, labels, views, wiki and issue templates |
| Real sanitized ChatGPT validation | Open | Issue #13 |
| ChatGPT Alpha validation matrix | In progress, P0 | Issue #15 |
| Real sanitized Grok validation | Open | Issue #13 |
| Large-archive benchmark thresholds | In progress | Issue #11 |

## GitHub tracking state

- Issue #12, project bootstrap and governance, is closed and marked `Done`.
- Issue #11, benchmark thresholds, is `In Progress`, `P1`, and assigned to
  `totalbrain`.
- Issue #13, the MVP readiness gate, is `In Progress`, `P0`, assigned to
  `totalbrain`, and tracked under Stage 7.1.
- Issue #14, the provider-neutral virtual adapter, is complete and marked
  `Done` on the public Project.
- Issue #15 is the active ChatGPT Alpha validation matrix. It must pass before
  ChatGPT code is considered for Beta.
- Stage 8, 9, and 10 issues remain planned work and are assigned to their
  corresponding milestones; they must not be treated as completed MVP work.

## Release position

The latest published package release is `v0.1.5`. New provider implementation
code is developed on `develop` and validated on `alpha`; `main` and `beta`
receive synchronized documentation and approved release content. No stable
MVP release has been declared.

## Next acceptance gate

Keep source exports outside GitHub. After sanitization, validate ChatGPT and
Grok independently for counts, IDs, timestamps, roles, branches, content
parts, attachments, tool metadata, warnings, duplicate import, rollback,
search, browse, export, rebuild, migration, backup/restore, retention, and
deterministic hashes. Record only non-sensitive observations and make the
explicit decision `ready`, `ready with limitations`, or `not ready` in Issue
#13.
