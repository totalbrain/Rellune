# Development lifecycle

This document defines the lifecycle at a high level. The detailed, authoritative
branch, documentation, test, and automation policy is
[Branch and Documentation Governance](development/BRANCH-AND-DOCUMENTATION-GOVERNANCE.md).

## Branch model

| Branch | Purpose | Allowed content before the MVP Beta exists |
|---|---|---|
| `develop` | Canonical integration branch for active implementation and project governance | Product code, tests, synthetic fixtures, documentation, schemas, CI and development automation |
| `alpha` | Validation branch for a coherent Alpha candidate | Candidate product code, tests/fixtures required to validate it, validation evidence, and matching documentation |
| `beta` | Reserved for the future MVP Beta candidate | Documentation and non-product repository metadata only; no product source, executable product tests, or development/build scripts |
| `main` | Public stable documentation and project-information branch until MVP Beta is approved | Documentation and non-product repository metadata only; no product source, executable product tests, or development/build scripts |

The `main` and `beta` content boundary is temporary and intentional. They
will receive product code only when the MVP Beta candidate has passed its
acceptance gates and is explicitly promoted for the future release.

## Short-lived work branches

Use short-lived branches created from `develop`:

- `feature/<short-name>` — product capabilities.
- `fix/<short-name>` — product defects.
- `test/<short-name>` — test infrastructure or coverage work.
- `docs/<short-name>` — product, architecture, process, policy, and workflow documentation.
- `chore/<short-name>` — maintenance and non-feature repository work.

All normal work enters `develop` through a Pull Request. Do not create a
separate permanent branch for documentation. Contributors without write
access should use Fork & Pull and target `develop`.

After a Pull Request is merged, delete its short-lived head branch. Enable
GitHub's automatic deletion of merged head branches where available. Never
delete a managed branch (`develop`, `alpha`, `beta`, or `main`) through
this cleanup policy.

## Documentation and operational governance

Documentation is a maintained engineering asset, not merely explanatory
material. Product definitions, architecture, schemas, ADRs, debugging
procedures, development discipline, CI/CD workflows, contribution rules, and
release procedures can all affect implementation and delivery.

The canonical working version of these materials lives on `develop`.
Changes follow the same Pull Request discipline as code. When a document
changes expected runtime behavior, data handling, interfaces, tests, CI, or
developer actions, the Pull Request must include the corresponding
implementation/configuration/test changes, or explicitly record why no code
change is required and what follow-up is tracked.

Do not routinely promote documentation-only changes to `alpha`. Promote
documentation to `alpha` only when it is part of the evidence or operating
instructions for the specific candidate being validated, or when the
documentation change itself alters the validation procedure. `beta` and
`main` receive deliberate documentation snapshots, not automatic mirrors of
every `develop` commit.

## Tests and fixtures

Tests are executable development assets and remain with the code they verify:

- Active product tests, test helpers, and synthetic fixtures belong on `develop`.
- The tests and fixtures needed to validate a candidate travel with that candidate to `alpha`.
- Before the MVP Beta is accepted, product tests, test runners, and development test scripts do not belong on `beta` or `main`.
- Public fixtures must be synthetic or properly sanitized. Real personal exports, secrets, tokens, and raw private conversation content must never be committed.

Documentation-only checks are repository automation, not product tests. They
may run on documentation branches without copying the product test suite to
`main` or `beta`.

## Versioning

Rellune follows Semantic Versioning for product releases:

- `MAJOR`: incompatible archive/API or canonical-schema changes.
- `MINOR`: backward-compatible MVP/V1 capabilities.
- `PATCH`: backward-compatible fixes and hardening.
- Pre-releases use `-alpha.N` and `-beta.N` suffixes.

The canonical archive format and schema versions are independent of the
application version and must be documented separately.

## Candidate and release flow

1. Develop code, tests, fixtures, documentation, and automation on `develop`.
2. Open a PR from a short-lived work branch into `develop`; run the applicable checks and review the complete impact.
3. Promote a coherent, reviewed candidate from `develop` to `alpha` when it is ready for provider validation.
4. Validate the candidate using the matching tests, sanitized real-export evidence, and candidate-specific documentation.
5. Only after the MVP Beta acceptance gate is met, create/promote the MVP Beta candidate to `beta`.
6. After Beta acceptance, promote the approved product source and matching documentation to `main`, then establish the normal product release process.

Until step 5, `beta` and `main` remain documentation-only. Do not use the
old pre-MVP package-release workflow to bypass this boundary. The release
automation must be redesigned and explicitly approved as part of the MVP Beta
promotion work.

## Definition of done

A task is complete only when its implementation (if any), tests, fixtures,
documentation, privacy impact, migration impact, automation impact, and
Issue/Project status have been reviewed together. A documentation change that
changes engineering behavior is not complete merely because the Markdown
file was edited.


## Project work-item governance

The GitHub Project work-item lifecycle (Workflow Status definitions, transition rules,
Definition of Ready, Definition of Done, WIP limits, and release gates) is
defined in
[Branch and Documentation Governance](development/BRANCH-AND-DOCUMENTATION-GOVERNANCE.md),
Sections 10–15. The operational Issue-to-PR procedure is summarized in
[Branch and Actions Workflow](development/BRANCH-AND-ACTIONS-WORKFLOW.md).

The Project's Workflow Status field describes the state of an Issue; branch names describe the
candidate/release lifecycle. Do not conflate the two. Closing an Issue or
merging a PR does not independently authorize Alpha/Beta promotion or a
stable release.
