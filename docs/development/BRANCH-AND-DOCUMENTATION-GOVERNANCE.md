# Branch and Documentation Governance

**Status:** Active working policy  
**Applies to:** Maintainers, contributors, AI coding agents, CI/CD, tests, and repository automation  
**Canonical branch:** `develop`

This document is the authoritative operational policy for branch responsibilities,
documentation changes, test placement, candidate promotion, and automation.
The [Development Lifecycle](../DEVELOPMENT-LIFECYCLE.md) summarizes it;
[Branch and Actions Workflow](BRANCH-AND-ACTIONS-WORKFLOW.md) provides the
step-by-step procedure.

## 1. Core principles

1. `develop` is the canonical, current working state of the project.
2. Product code, tests, synthetic fixtures, product documentation, architecture,
   ADRs, engineering discipline, runbooks, CI definitions, and development
   automation evolve together on `develop`.
3. Documentation is an engineering control surface. A change to a procedure,
   contract, schema, policy, workflow, or debugging guide can require code,
   test, configuration, permission, or automation changes.
4. Candidate branches represent coherent snapshots. They are not mirrors of
   every subsequent commit on `develop`.
5. Until the MVP Beta acceptance gate is passed, `beta` and `main` contain
   no product code, executable product tests, or product build/development
   scripts.
6. No policy document can claim a behavior is implemented unless the
   corresponding implementation and evidence exist.

## 2. Branch responsibilities

| Branch | Purpose | Content before MVP Beta acceptance |
|---|---|---|
| `develop` | Main integration and active work | Product code, tests, synthetic fixtures, all current docs/contracts/ADRs, CI and development tooling |
| `alpha` | Candidate validation | Candidate product code, required tests/fixtures, validation evidence, and candidate-specific instructions |
| `beta` | Reserved future MVP Beta candidate | Documentation, release/acceptance information, passive repository metadata, documentation-only checks |
| `main` | Public stable project information until MVP Beta is accepted | Documentation, approved project/release information, passive repository metadata, documentation-only checks |

The no-product-code boundary on `main` and `beta` is a deliberate
pre-release phase, not a permanent claim that a software project's stable
branch should never contain source code. After the MVP Beta is accepted, an
explicit promotion decision and release ADR/checklist will define when product
source, tests, and release automation enter `beta` and then `main`.

## 3. Short-lived branches and PR destinations

Create short-lived branches from the latest `develop`:

- `feature/<name>`: product capability or feature.
- `fix/<name>`: product defect.
- `test/<name>`: test coverage, fixtures, test helpers, or test infrastructure.
- `docs/<name>`: product, architecture, process, policy, runbook, workflow, or contributor documentation.
- `chore/<name>`: maintenance and repository housekeeping.

All normal contribution PRs target `develop`. Do not send routine work PRs to
`alpha`, `beta`, or `main`. Maintainers alone promote coherent candidates.
After merge, delete the short-lived branch; enable automatic deletion of merged
head branches in GitHub settings.

External contributors use Fork & Pull: create a fork, create a work branch
there, and open a PR targeting upstream `develop`. They do not need to browse
or manage the internal candidate/release branches.

## 4. Documentation change impact

Every PR that changes documentation, workflow definitions, repository policy,
or developer instructions must identify its impact category:

| Category | Examples | Required treatment |
|---|---|---|
| Descriptive | Clarification, typo, link, explanation of existing behavior | Check factual accuracy, links, terminology, and references |
| Developer procedure | Debugging, local setup, test procedure, contribution steps, release runbook | Check examples, commands, affected scripts, templates, and workflow files |
| Product contract/behavior | Data retention, import behavior, schema, CLI/API contract, privacy/security guarantees | Include required implementation/schema/migration/tests in the same PR, or clearly mark as proposed/not implemented and track follow-up |
| Governance/automation | Branch rules, CI/CD, permissions, Actions, release process | Review the actual workflow/configuration and security implications, not only prose |

A document may intentionally describe a future proposal. Label it clearly
(e.g. Proposed, Planned, Not implemented) and do not let users or contributors
mistake it for current behavior.

If documentation and implementation disagree:
1. State the discrepancy in the PR.
2. Determine whether the implementation or the document is authoritative for
   the current release.
3. Correct the document and code/configuration as appropriate.
4. Add a regression test or automated check when the discrepancy could recur.

Do not perform a full code-vs-document audit for every wording change. The
review depth must match the impact category. However, changes to behavioral
contracts or engineering procedures must be checked against the affected
implementation and tooling.

## 5. Documentation promotion

`develop` holds the latest accepted project knowledge and operating rules.
Documentation is not automatically copied to `alpha` after every change.

Promote documentation to `alpha` only when it is needed to understand,
reproduce, or validate the specific Alpha candidate, or when the documentation
change alters that candidate's validation procedure. Candidate documentation
must describe the candidate actually under test; unrelated evolving docs stay
on `develop`.

Before MVP Beta acceptance:
- `beta` receives only deliberately selected release/acceptance documentation
  and passive repository metadata.
- `main` receives approved public-facing documentation and project information.
- Never merge all of `develop` into `beta` or `main`.
- Never cherry-pick a document whose instructions require code, tests, scripts,
  or settings absent from the destination branch.

After the MVP Beta gate, define a new release synchronization policy for
source, tests, docs, and release artifacts. Do not infer that future policy
from the current documentation-only phase.

## 6. Test and fixture policy

Tests are executable development assets, not documentation.

| Asset | `develop` | `alpha` | `beta` before MVP Beta | `main` before MVP Beta |
|---|---:|---:|---:|---:|
| Product unit/integration/regression tests | Yes | Candidate-required subset/full gate | No | No |
| Test helpers and test runners | Yes | Only what candidate validation needs | No | No |
| Synthetic fixtures | Yes | Candidate-required subset | No | No |
| Sanitized public regression fixtures | Yes, after privacy review | Candidate-required subset | No | No |
| Real personal exports/raw conversation data | No | No | No | No |
| Documentation lint/link checks | Yes | If needed for candidate docs | Yes | Yes |
| Product build/package scripts | Yes | Candidate/release validation as needed | No | No |

Tests should live close to the product or subsystem they validate, normally
under the repository's `tests/` tree for this project. A change in product
behavior must include or update tests in the same PR whenever practical.
Regression tests belong on `develop` before a corrected candidate is promoted
to `alpha`.

Fixtures must be synthetic or demonstrably sanitized. Never commit personal
conversation exports, credentials, tokens, private attachments, or raw user
content. Keep real validation archives outside GitHub and record only
non-sensitive counts, hashes, warnings, and observations.

## 7. GitHub Actions and executable automation

Workflow YAML is executable automation configuration, even though it is not
product application source code. Shell/PowerShell commands embedded in a
workflow are executable instructions as well.

Before MVP Beta:
- `develop` and `alpha` may run product CI and candidate validation.
- `beta` and `main` may contain only repository-governance or documentation
  workflows (for example, whitespace and Markdown checks).
- A docs-only workflow must not install, test, build, package, publish, or
  deploy Rellune.
- Do not keep a product release workflow active on documentation-only
  `main` or `beta`.
- Review workflow permissions, token scope, third-party Action pinning,
  secrets, and event-trigger trust boundaries.

## 8. Branch protection and maintainer constraints

Managed branches are `develop`, `alpha`, `beta`, and `main`.
Recommended protections:
- Require PRs for changes.
- Require the branch-appropriate CI check.
- Disallow force pushes and branch deletion.
- Require conversation resolution.
- Enforce rules for administrators where a safe recovery path exists.
- Do not require an approving review while there is only one maintainer;
  enable one independent approval when a second maintainer is available.
- Do not require Code Owner approval from the sole owner on their own PRs.

The repository protection script is an operator aid, not proof that settings
have been applied. Verify the actual GitHub settings after running it.

## 9. Promotion and cleanup

- Feature/fix/test/docs/chore branches are temporary and deleted after merge.
- `develop` -> `alpha` is an explicit candidate promotion.
- `alpha` -> `beta` is prohibited until the MVP Beta acceptance gate passes.
- `beta` -> `main` is an explicit approved release promotion.
- Never use branch synchronization as a substitute for review or candidate
  acceptance.
