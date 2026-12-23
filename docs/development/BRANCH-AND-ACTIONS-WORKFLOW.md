# Rellune branch and GitHub Actions workflow

This is the operational companion to
[Branch and Documentation Governance](BRANCH-AND-DOCUMENTATION-GOVERNANCE.md),
which is authoritative if wording differs.

## Branch flow

```text
fork or short-lived work branch
  feature/* | fix/* | test/* | docs/* | chore/*
                    |
                    | Pull Request
                    v
                 develop
                    |
                    | reviewed candidate promotion
                    v
                  alpha
                    |
                    | MVP Beta acceptance gate
                    v
                   beta
                    |
                    | approved MVP Beta promotion
                    v
                   main
```

Promotion is a deliberate maintainer action. GitHub Actions verifies changes;
it does not automatically merge or promote branches.

## Branch responsibilities before MVP Beta

| Branch | What belongs there | What is excluded |
|---|---|---|
| `develop` | Product code, all active tests, synthetic fixtures, product/architecture docs, ADRs, developer discipline, workflows, CI and development tools | Stable-release claims |
| `alpha` | A coherent candidate: product code, matching tests/fixtures, validation evidence, and candidate-specific operating documentation | Unrelated ongoing development |
| `beta` | Documentation snapshots, release-plan/acceptance documentation, passive repository metadata, documentation-only automation | Product source, executable product tests, product build scripts, packaging code |
| `main` | Public project/product/architecture documentation, contribution guidance, approved status and release information, passive repository metadata, documentation-only automation | Product source, executable product tests, product build scripts, packaging code |

GitHub Actions YAML is executable automation configuration, not product
source code. It may exist on documentation-only branches only for repository
governance and documentation checks. Such workflows must not build, test,
package, publish, or deploy the product. Product CI and release automation
remain with the development/candidate lifecycle until the future MVP Beta
promotion is designed.

## Work branch and Pull Request procedure

1. Start from the latest `develop`:
   ```bash
   git switch develop
   git pull --ff-only origin develop
   git switch -c docs/update-import-discipline
   ```
2. Keep the branch focused. A documentation branch is appropriate for a
   process clarification only when it does not leave a known implementation or
   test change incomplete.
3. Open a PR targeting `develop`, describe the motivation, affected
   documents/components, compatibility impact, and validation performed.
4. Wait for required checks and review. Resolve review threads.
5. Merge the PR. Delete the short-lived branch (prefer GitHub automatic
   deletion).
6. If the change belongs in an Alpha candidate, explicitly promote the
   relevant documentation together with that candidate; do not routinely
   mirror all documentation changes to `alpha`.

External contributors should work in a fork and open a PR from their fork to
`develop`. They do not need to check out or understand `alpha`, `beta`, or
`main` to contribute.

## Documentation impact review

For every documentation/process/workflow change, classify its impact:

- **Descriptive only:** clarifies existing behavior; verify links, terminology,
  and consistency with the current implementation.
- **Developer procedure:** changes how contributors build, debug, test,
  investigate, review, or release; check affected scripts, workflow files,
  templates, and examples.
- **Behavioral/contractual:** changes expected product behavior, data
  preservation, schema, API/CLI, security, or privacy; include matching code,
  schema, migration, or tests in the same PR, or record an explicit follow-up
  and mark the behavior as not implemented.
- **Governance/automation:** changes branch policy, CI/CD, permissions,
  release rules, or repository automation; inspect the actual GitHub workflow
  and settings implications, not only the prose.

Do not describe a proposed or planned behavior as implemented. If documentation
and code disagree, record the discrepancy and resolve it through a PR; the
document does not silently override the running implementation.

## Test and fixture placement

- Product unit, integration, regression, adapter, migration, and CLI tests live
  in `tests/` on `develop`.
- Synthetic and sanitized fixtures used by those tests live under
  `tests/fixtures/` on `develop`.
- The tests and fixtures required for a candidate are promoted with its code to
  `alpha`.
- Product tests, test helpers, raw export fixtures, and product build scripts
  are excluded from `beta` and `main` until the MVP Beta is accepted.
- Documentation lint/link checks are separate repository checks and do not
  require the product test suite.

Never commit real personal exports or unsanitized conversation content. Keep
source archives outside GitHub; store only synthetic or demonstrably sanitized
regression fixtures.

## CI and automation boundaries

- `develop` and `alpha` run product CI: supported Python matrix, compilation,
  unit/integration tests, and CLI smoke tests.
- `beta` and `main` run documentation/repository checks only before MVP Beta.
- A docs-only workflow must not reference `pyproject.toml`, the product
  package, `tests/`, installer scripts, or product build artifacts.
- Workflow changes are executable automation changes. Review permissions,
  third-party Action pinning, token scope, secret exposure, and the event
  context before merging.
- CI reports status; it does not perform branch promotion.
- Do not retain an enabled product release workflow on a docs-only branch.
  The previous tag-triggered package release workflow is incompatible with
  the pre-MVP `main`/ `beta` content boundary and must be replaced or
  reintroduced only as part of the approved MVP Beta release design.

## Promotion and recovery

- Promote only reviewed, coherent candidates; do not merge all of `develop`
  into `alpha` just to synchronize documentation.
- If an Alpha validation finds a defect, add a synthetic regression test on
  `develop`, fix the implementation, then promote the corrected candidate.
- If candidate instructions or acceptance criteria change, update the
  candidate-specific documentation on `alpha` and preserve the evidence
  associated with that candidate.
- A Beta regression returns to `develop`; re-run the relevant Alpha gate
  before recutting the candidate.
- Never cherry-pick a document into `main` or `beta` if it depends on code,
  tests, configuration, or procedures that do not exist on that destination.


## Project work-item execution procedure

The canonical Workflow Status definitions, allowed transitions, Definition of Ready,
Definition of Done, WIP limits, and release gates are maintained in
[Branch and Documentation Governance](BRANCH-AND-DOCUMENTATION-GOVERNANCE.md),
Sections 10–15. Follow that policy when updating the GitHub Project's Workflow Status field.

Operational sequence:

1. Create or capture an Issue and add it to the Project as **Inbox**.
2. During **Triage**, classify type/area/priority/stage, clarify scope and acceptance criteria, identify dependencies and owner, and decide whether to accept it.
3. Move accepted but unrefined work to **Backlog**. Move it to **Ready** only after applicable DoR criteria pass.
4. Move to **In Progress** when work actually starts. If blocked, record the dependency, owner, impact, and next action before using **Blocked**.
5. Open a PR targeting `develop`. Keep the Issue in **In Review** only while a submitted change is awaiting review. Return it to In Progress when substantive changes are requested.
6. After review, move to **Validation** when acceptance checks remain. Move to **Done** only when the Issue's DoD is satisfied and evidence is linked.
7. Close rejected, duplicate, or superseded work as **Won't Do** with a recorded reason.

Do not infer that a merged PR means a feature has shipped. Candidate promotion
and releases require the separate gates in the governance policy. Project
automation may assist with clerical transitions but must not approve
acceptance, promote branches, or publish releases.
