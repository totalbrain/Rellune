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


## 10. Project management workflow

This section extends the branch and documentation policy with the authoritative
work-item lifecycle used by the Rellune GitHub Project. The Project board is
the operational view; Issues define work and acceptance criteria; Pull
Requests record proposed changes and review; managed branches and release
evidence control candidate promotion. None of these surfaces replaces another.

### 10.1 Work item types

Use the smallest independently trackable unit:

- **Epic / Initiative:** A broad outcome decomposed into linked Issues.
- **Feature:** A capability or user outcome.
- **Task:** A bounded engineering, research, documentation, or operational unit.
- **Bug:** A defect with observed and expected behavior.
- **Spike / Investigation:** Time-bounded uncertainty reduction whose output is findings, a decision, prototype, benchmark, or follow-up Issues.
- **Documentation:** A change to product, architecture, process, policy, runbook, or contributor guidance.
- **Chore:** Maintenance, tooling, dependency, or repository housekeeping.

Record dependencies as Issue links. Use Milestones for delivery goals or roadmap stages. Continue using the repository's existing label taxonomy (`type:*`, `area:*`, `priority:*`, and `stage:*`) as the source for classification; do not duplicate labels as Project fields unless a specific view or automation requires it.

### 10.2 Canonical Workflow Status definitions

The following Workflow Status values describe the state of a work item, not the release stage.

| Workflow Status | Definition | Entry / exit rule |
|---|---|---|
| **Inbox** | Newly captured, not yet assessed | Enter when a new Issue is added. Exit to Triage. |
| **Triage** | Assessing scope, value, type, priority, risk, ownership, and destination | Exit to Backlog, Ready, or Won't Do. |
| **Backlog** | Accepted work that is not yet ready or scheduled for execution | Exit to Ready when refined; return to Triage if its validity or scope is unclear. |
| **Ready** | Understood, sufficiently specified, and unblocked | Enter only after applicable Definition of Ready checks pass. Exit to In Progress or back to Backlog if assumptions/dependencies change. |
| **In Progress** | Active investigation, design, implementation, or documentation | Exit to Blocked, In Review, or Backlog. |
| **Blocked** | Cannot make meaningful progress due to a concrete dependency, decision, access, environment, or prerequisite | Record blocker, dependency owner, impact, and next action/review point. Return to the previous active state, normally In Progress, when unblocked. |
| **In Review** | A proposed change or substantial artifact is awaiting review | Enter when a PR is ready for review or an artifact is submitted. Return to In Progress for requested changes; proceed to Validation when review is complete. |
| **Validation** | Review-approved or merged work is being checked against acceptance criteria and relevant risks | Return to In Progress on failure; move to Done only when evidence satisfies the DoD. |
| **Done** | Issue acceptance criteria and applicable Definition of Done are satisfied | Requires linked evidence. A merged PR or branch promotion alone is insufficient. Reopen only with an explanation and evidence. |
| **Won't Do** | Explicitly rejected, superseded, duplicate, or no longer justified | Terminal unless the decision is explicitly revisited; record the reason and close using the appropriate GitHub reason. |

Inbox is not Backlog: Inbox is unassessed; Backlog is accepted. Blocked is not a priority. In Review is not Validation. Done is an Issue-level completion state and does not claim that a capability has shipped in `main` or been released.

### 10.3 Allowed transitions

Normal transitions are:

```text
Inbox -> Triage
Triage -> Backlog | Ready | Won't Do
Backlog -> Ready | Triage | Won't Do
Ready -> In Progress | Backlog | Blocked
In Progress -> Blocked | In Review | Backlog
Blocked -> In Progress | Backlog | Won't Do
In Review -> In Progress | Validation
Validation -> In Progress | Done
Done -> In Progress (reopen with explanation)
```

A state may be skipped only when the omitted activity genuinely does not
apply; explain non-obvious skips in the Issue. Small documentation-only work
may move from In Review directly to Done after review and link/consistency
checks. Documentation changing a contract, security/privacy statement,
procedure, CI, or automation must undergo the corresponding validation.

When review requests substantive changes, return the item to In Progress.
When validation fails, return it to In Progress and create or link a defect
if the failure is independently actionable. Do not leave Blocked without a
recorded next action. Do not mark Done merely because a PR merged, a branch
was promoted, or a milestone ended.

### 10.4 Definition of Ready (DoR)

An item may enter Ready only when applicable criteria are satisfied:

- [ ] The problem, opportunity, or required outcome is clear.
- [ ] Scope and important exclusions are stated.
- [ ] Type, area, priority, and relevant roadmap stage are identified.
- [ ] An observable result or decision is described.
- [ ] Acceptance criteria are testable or reviewable.
- [ ] Dependencies, assumptions, risks, and known blockers are recorded.
- [ ] An owner or next decision-maker is identified.
- [ ] The target branch/destination is consistent with this governance policy.

Additional criteria:

- **Feature / Bug:** distinguish expected from observed behavior; describe user impact, compatibility implications, affected data/schema/API/CLI/provider surfaces, and a test/validation approach.
- **Documentation / Process:** identify audience and authoritative document; classify impact as descriptive, developer procedure, product contract/behavior, or governance/automation; identify affected code, tests, scripts, templates, CI, or repository settings.
- **Spike / Investigation:** state the question, decision to be enabled, timebox/stopping condition, and expected output.

If the criteria are not met, keep the item in Triage or Backlog. Do not begin implementation merely to discover basic requirements.

### 10.5 Definition of Done (DoD)

An Issue is Done only when all applicable checks are satisfied and evidence is linked from the Issue or PR:

- [ ] Acceptance criteria are met, or an explicit scope/acceptance change is recorded.
- [ ] The implementation or requested artifact is present on the correct branch.
- [ ] Required review is complete, review threads are resolved, and applicable CI checks pass.
- [ ] Tests are added or updated for behavior that can regress; omissions are justified.
- [ ] Documentation, examples, and operational instructions match delivered behavior.
- [ ] Security, privacy, data handling, compatibility, and migration implications are reviewed where applicable.
- [ ] No required follow-up or unresolved blocker remains; deferred work is tracked in linked Issues.
- [ ] The Issue links to the merged PR, decision, evidence, or resulting artifact.
- [ ] Project status, labels, milestone, and linked work accurately reflect the result.

For documentation, additionally verify terminology, links, metadata, commands,
paths, examples, and cross-references. Claims about implementation must match
code and the current release. If a process or behavioral change requires code,
configuration, tests, or permissions, include those changes or explicitly
record a tracked follow-up and label the behavior as proposed/not implemented.

For engineering work, consider failure and rollback paths, privacy-safe
diagnostics, migration, backup/restore, retention, compatibility, and
regression coverage whenever affected.

Rellune may have a single maintainer. Do not invent an independent approval
requirement that cannot be met. The maintainer must still inspect the complete
diff, use the relevant checklist, run applicable checks, and record residual
risk. Independent review can become mandatory when a second qualified
maintainer is available and branch protection is updated accordingly.

## 11. Release gates

Work-item completion and release authorization are separate decisions. The
branch sequence remains `develop` -> `alpha` -> `beta` -> `main`, with
explicit maintainer-controlled promotion.

### Gate A — Merge to develop

- PR targets `develop` from a short-lived branch.
- Applicable review and product CI pass.
- Issue acceptance criteria and DoD are met.
- Follow-up work is linked rather than left as an undocumented comment.

**Result:** accepted integration work on `develop`; not an Alpha or Beta release.

### Gate B — Promote a candidate to alpha

- Candidate scope and included Issues/PRs are declared.
- The candidate is a coherent, reviewed snapshot from `develop`.
- Candidate code, required tests/fixtures, and matching validation documentation travel together.
- Product CI passes on the candidate.
- Known limitations, provider coverage, and recovery considerations are recorded.
- The maintainer explicitly authorizes promotion.

**Result:** an Alpha candidate ready for validation. Do not routinely mirror all
ongoing `develop` documentation to `alpha`.

### Gate C — MVP Beta acceptance

The authoritative readiness work is tracked in
[Issue #13](https://github.com/totalbrain/rellune/issues/13); the ChatGPT
validation matrix is tracked in
[Issue #15](https://github.com/totalbrain/rellune/issues/15).

The gate requires representative sanitized ChatGPT and Grok exports to be
validated independently. Evidence must cover counts, identities, timestamps,
roles, branches, content parts, attachments/artifacts, tool metadata,
unknown-field warnings, provenance, duplicate re-import, rollback, search,
browse, export, rebuild, migration, backup/restore, retention, and
deterministic integrity where applicable. Security/privacy checks and
benchmark thresholds must be recorded. Raw personal exports and private
content must remain outside GitHub.

The acceptance record must state `ready`, `ready with limitations`, or
`not ready`. P0 blockers must be resolved or explicitly accepted by the
authorized maintainer with documented risk. CI success alone cannot satisfy
this gate.

**Result:** explicit authorization or rejection of the MVP Beta candidate.

### Gate D — Promote to beta

- Gate C has passed and its evidence is linked.
- Candidate source and tests are promoted deliberately under an approved plan.
- Version, compatibility, migration/backup notes, known limitations, and rollback plan are documented.
- Product CI and candidate validation pass on the Beta candidate.
- The maintainer records authorization.

**Result:** an MVP Beta candidate. The pre-MVP documentation-only boundary on
`beta` is lifted only through this approved promotion.

### Gate E — Stable release on main

- Beta acceptance criteria are met; release-blocking defects are closed or explicitly dispositioned.
- Release notes, version, artifacts, provenance/checksums where applicable, installation/upgrade instructions, and support limitations are prepared.
- Security, privacy, and data-preservation risks are reviewed.
- Exact source commit and release tag are identified.
- The maintainer authorizes promotion to `main` and publication.

**Result:** an approved stable release. A tag or successful workflow run is
not, by itself, release authorization.

## 12. Priority, WIP, and Project views

Keep the existing priority labels as the source of priority:

- **P0 — Immediate:** blocks the MVP gate or creates critical security/data-loss risk.
- **P1 — Next:** required for the next planned milestone or materially reduces release risk.
- **P2 — Planned:** valuable but not required for the immediate gate.
- **P3 — Later:** low urgency or deferred.

Priority and Workflow Status are independent. A P0 item can be Blocked; a P2 item may
be In Progress only when the trade-off is intentional.

For the current solo-maintainer operating model, use a soft WIP limit of two
active implementation/investigation Issues in In Progress, excluding items
that are genuinely waiting in Blocked. Aim for no more than one item awaiting
the maintainer's review at a time. These are operating limits, not enforced
GitHub constraints; document exceptions for urgent P0 work or small,
independent documentation changes.

Recommended Project views:

1. **Workflow (Board):** grouped by Workflow Status; show Priority, Type, Area, Stage, Assignee, and Milestone.
2. **Backlog (Table):** exclude Done and Won't Do; sort by Priority, Stage, and Milestone.
3. **Roadmap:** organize by Milestone/target window; do not use it as a substitute for release gates.
4. **Blocked & Review (Table):** show blocker, dependency owner, last update, and linked PR.
5. **Release Readiness (Table):** show candidate milestone, gate evidence, and unresolved P0/P1 items.

Use existing labels for Priority, Type, Area, and Stage. Add Project fields
only when they hold information not reliably represented by labels,
milestones, assignees, or linked PRs. Do not make Start Date, Target Date,
Target Branch, or Blocker Owner mandatory until their maintenance value is
demonstrated.

The canonical Workflow Status vocabulary remains explicit even if the Board view
groups or hides low-activity states. Inbox and Triage may be reviewed together
as a triage lane, but Backlog, Ready, In Progress, In Review, and Validation
must not collapse into a generic Open state.

## 13. Project automation boundaries

Automation may reduce clerical work but must not make acceptance or release
decisions.

Permitted candidates, after testing on non-critical Issues:

- Add new Issues to the Project with Workflow Status Inbox.
- Set In Review when a linked PR is ready for review; a Draft PR is not review-ready.
- Flag stale Blocked items and request a blocker/next-action update.
- On PR merge, suggest Validation or Done only when the Issue's criteria make that transition deterministic; otherwise require maintainer confirmation.
- Synchronize closed Issues with Done or Won't Do only when the close reason is unambiguous.

Never automate branch promotion, MVP acceptance, or release publication based
solely on a label, status, tag, PR merge, or CI result. Never mark an Issue
Done while required evidence or linked work remains incomplete. Never move an
item out of Blocked without evidence that its blocker is removed.

Any automation change is governance/automation work and must be reviewed
against the actual workflow files, permissions, repository settings, and
security implications—not merely documented as prose.

## 14. Contributor and AI-agent workflow obligations

Contributors and AI coding agents must read the relevant product, architecture,
and governance documents; work from a short-lived branch based on current
`develop`; keep PR scope aligned with its Issue; update the Project when the
real work state changes; record blockers and assumptions; and distinguish
implemented behavior from proposals. They must not claim a test, review,
validation, merge, or release occurred without evidence. Release promotion
and authorization remain maintainer responsibilities.

## 15. Adoption and configuration status

This workflow extends the existing governance policy; it does not assert that
the live GitHub Project already has these Workflow Status options, views, fields, or
automations. Adoption must be performed and verified separately:

1. Approve this policy through the normal PR process.
2. Configure the Project Workflow Status options and the Workflow, Backlog, and Release Readiness views.
3. Map existing Issues to the canonical statuses without changing their meaning or closing work prematurely.
4. Add low-risk automations incrementally and verify them on test Issues.
5. Capture a real Board screenshot only after the live Project reflects the approved configuration.

Until configuration is verified, distinguish **documented policy** from
**implemented Project settings** in status reports and screenshots.
