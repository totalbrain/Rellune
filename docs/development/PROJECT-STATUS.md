# Rellune project status

**Snapshot date:** 2026-12-20  
**Project board:** [RellunePrj](https://github.com/users/totalbrain/projects/12)  
**Repository:** [totalbrain/rellune](https://github.com/totalbrain/rellune)

## Current truth

Rellune is an **Alpha technical preview**, not a validated MVP. The local
runtime, CLI, synthetic integration coverage, GitHub governance, and product
CI are present on the development/candidate branches. MVP readiness still
depends on representative, sanitized ChatGPT and Grok exports passing the
real-export gate in [Issue #13](https://github.com/totalbrain/rellune/issues/13).

## Branch model

- `develop`: canonical working branch containing product source, tests,
  synthetic fixtures, current documentation, and development automation.
- `alpha`: candidate validation branch containing the code/tests needed for
  the candidate and its matching validation documentation.
- `beta`: reserved for the future MVP Beta; documentation-only until the MVP
  Beta acceptance gate is approved.
- `main`: public project/documentation branch; documentation-only until the
  MVP Beta candidate is accepted and promoted.

The documentation-only boundary on `main` and `beta` is intentional. Product
code, executable product tests, packaging code, and product development
scripts must not be copied there before the MVP Beta acceptance decision.
See [Branch and Documentation Governance](BRANCH-AND-DOCUMENTATION-GOVERNANCE.md).

## Verified progress

| Area | Status | Evidence |
|---|---|---|
| Local importer, SQLite persistence, search, browse, export, backup/restore, migration, retention | Complete for the Alpha preview | Stage 7 implementation and release checklist |
| Synthetic integration coverage | Complete for the current preview | Existing local test suite |
| ChatGPT export forensics and mapping | In progress / improved | `e8d573a`, `fa6535d` |
| Provider-neutral virtual adapter | Complete for development baseline | `6494092`, ADR-008 |
| Product CI | Configured for `develop` and `alpha` | `.github/workflows/ci.yml` |
| Documentation checks | Configured for all managed branches | `.github/workflows/docs.yml` |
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
  ChatGPT code is considered for the future MVP Beta.
- Stage 8, 9, and 10 issues remain planned work and must not be treated as
  completed MVP work.

## Release position

The latest published package release is `v0.1.5`. This is an Alpha technical
preview, not the MVP Beta. Product implementation and tests remain on
`develop` and the relevant candidate branch. The previous tag-triggered
package release workflow is disabled/removed pending an explicit MVP Beta
release design. Do not infer a production-ready release process from the
current preview.

## Next acceptance gate

Keep source exports outside GitHub. After sanitization, validate ChatGPT and
Grok independently for counts, IDs, timestamps, roles, branches, content
parts, attachments, tool metadata, warnings, duplicate import, rollback,
search, browse, export, rebuild, migration, backup/restore, retention, and
deterministic hashes. Record only non-sensitive observations and make the
explicit decision `ready`, `ready with limitations`, or `not ready` in
Issue #13.
