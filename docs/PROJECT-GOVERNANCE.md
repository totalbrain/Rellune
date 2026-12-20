# Project governance

## Product document hierarchy

- `docs/product/VISION.md` defines strategic intent, user value, and non-negotiable principles.
- `docs/product/CAPABILITY.md` is the canonical capability catalog, including status and dependencies.
- `docs/product/Product-Definition.md` remains authoritative for current product and MVP scope.
- Accepted ADRs remain authoritative for technical decisions.
- GitHub Issues and the Rellune Project board track proposals and executable work.
- Roadmaps summarize sequencing; changelog/releases record shipped behavior.

A VISION or CAPABILITY label is a classification, not an approval, priority, or release commitment.

## GitHub Project

The intended `Rellune Project` board is the source of truth for planned work.
Until the board is created, issue #12 is the temporary tracking hub. Use these
views and statuses:

- **Backlog** — accepted but not scheduled.
- **Ready** — scoped, documented, and ready for implementation.
- **In progress** — actively being developed.
- **In review** — pull request open and CI running.
- **Blocked** — waiting on a decision, fixture, permission, or dependency.
- **Done** — merged, tested, documented, and released or assigned to a release.

Recommended fields are `Status`, `Priority`, `Stage`, `Area`, `Target`, and
`Size`. Use milestones for release boundaries and labels for cross-cutting
classification.

## Issue taxonomy

- `VISION` — strategic product direction, principles, positioning, or long-term product boundary.
- `CAPABILITY` — a defined user-visible or system capability, feature concept, or capability change.
- `idea` — raw, untriaged product/technical proposal; add VISION or CAPABILITY after triage.
- `type:feature`, `type:bug`, `type:task`, `type:docs`, `type:security`
- `area:import`, `area:persistence`, `area:search`, `area:organization`,
  `area:export`, `area:privacy`, `area:cli`, `area:ci`
- `priority:P0`, `priority:P1`, `priority:P2`, `priority:P3`
- `stage:7.1`, `stage:8`, `stage:9`, `stage:10`
- `good first issue`, `help wanted`, `needs decision`

Use VISION and CAPABILITY independently. An issue may carry both only when it
genuinely changes strategic direction and defines a concrete capability.
Labels must not duplicate GitHub Project workflow status.

## Decision policy

Architecture, scope, provider contracts, data retention, and public API
changes require an ADR or an explicit update to an existing ADR. Security and
privacy issues must use the security reporting process and never include raw
exports in a public issue.
