# Development lifecycle

## Branching

| Branch | Purpose | Stability |
|---|---|---|
| `main` | Published docs, release metadata, and explicitly approved snapshots; no unfinished provider code | Alpha until validated |
| `develop` | Active provider-neutral implementation, adapters, tests, and fixtures | Development |
| `alpha` | ChatGPT provider completion and sanitized real-export validation from `develop` | Unstable validation |
| `beta` | Feature-frozen ChatGPT candidate after its Alpha gate | Candidate |

Short-lived work branches use `feature/`, `fix/`, `docs/`, `test/`, or
`chore/` prefixes and merge through pull requests. Direct pushes to `main`,
`develop`, `alpha`, and `beta` should be disabled in repository settings.
For dependent work, see the optional [stacked pull request workflow](STACKED-PR-WORKFLOW.md).
For the complete operational sequence, see [Branch and GitHub Actions workflow](development/BRANCH-AND-ACTIONS-WORKFLOW.md).

## Versioning

Rellune follows Semantic Versioning:

- `MAJOR`: incompatible archive/API or canonical-schema changes.
- `MINOR`: backward-compatible MVP/V1 capabilities.
- `PATCH`: backward-compatible fixes, docs, and hardening.
- Pre-releases use `-alpha.N` and `-beta.N` suffixes.

Every release requires a changelog entry, a Git tag, passing CI, and release
notes. The canonical archive format and schema versions are independent and
must be called out separately.

## Release flow

1. Develop provider-neutral code and tests on `develop`.
2. Promote the reviewed ChatGPT implementation to `alpha`.
3. Complete the ChatGPT Alpha checklist with sanitized local exports.
4. Freeze the accepted ChatGPT candidate in `beta`.
5. Run the full release checklist and backup/restore checks.
6. Promote only approved release content to `main`, update `CHANGELOG.md`, and tag `vX.Y.Z`.
7. GitHub Actions builds the package and publishes a GitHub Release artifact.

Release tags are accepted only when their commit is reachable from `main`.
CI runs independently for pushes and Pull Requests targeting all four managed
branches; it never performs branch promotion automatically.

## Definition of done

A task is complete only when code, tests, documentation, privacy impact,
migration impact, and issue/roadmap status are updated together.
