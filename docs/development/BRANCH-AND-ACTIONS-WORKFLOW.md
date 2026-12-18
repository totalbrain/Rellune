# Rellune branch and GitHub Actions workflow

This document is the operational guide for combining Rellune's branches,
Pull Requests, CI, provider validation, and releases.

## The branch pipeline

```text
feature/*, fix/*, test/*, docs/*
              |
              v
          develop
              |
              v
            alpha
              |
              v
             beta
              |
              v
             main
              |
              v
          vX.Y.Z release
```

The arrows represent promotion after review and acceptance; GitHub Actions do
not automatically merge or promote branches.

## Branch responsibilities

| Branch | What belongs there | What must not happen there |
| --- | --- | --- |
| `develop` | Provider-neutral code, `ReferenceFixtureAdapter`, real adapters under development, tests, synthetic fixtures, and integrations | No release tag or stable-release claim |
| `alpha` | The reviewed ChatGPT implementation, sanitized local-export validation, compatibility reports, and Alpha fixes | No claim that Grok or the final MVP is complete |
| `beta` | Feature-frozen ChatGPT candidate, release evidence, regression fixes, and final packaging checks | No new feature scope or experimental provider code |
| `main` | Approved documentation, release metadata, and approved release snapshots | No unfinished provider implementation |

`ReferenceFixtureAdapter` is a development reference, not a production
provider. Its compatibility alias `VirtualProviderAdapter` does not change
that rule.

## Normal development scenario

1. Create a short-lived branch from `develop`:

   ```powershell
   git switch develop
   git pull --ff-only origin develop
   git switch -c feature/example-change
   ```

2. Implement the change and its tests. Use `ReferenceFixtureAdapter` for
   provider-neutral service tests; use `ChatGPTAdapter` or `GrokAdapter` only
   for provider-specific mapping tests.
3. Open a Pull Request into `develop`.
4. Wait for CI and review. Resolve failures before merge.
5. After merge, promote the reviewed commit to `alpha` when it is part of the
   ChatGPT validation scope.
6. Perform the real sanitized validation locally. Keep raw exports and message
   text outside GitHub; record only counts, hashes, warnings, and limitations.
7. Promote to `beta` only after the Alpha checklist passes and the candidate is
   feature-frozen.
8. Promote to `main` only after the release checklist, CI, package build, and
   release notes are approved.

## CI workflow

The workflow in `.github/workflows/ci.yml` runs for:

- every push to `main`, `develop`, `alpha`, or `beta`;
- every Pull Request targeting one of those branches.

Each run tests Python 3.11, 3.12, and 3.13, then compiles the package,
executes the complete unittest suite, and runs a CLI smoke test. CI verifies a
branch or Pull Request; it does not promote or merge anything.

## Release workflow

The workflow in `.github/workflows/release.yml` starts when a `v*.*.*` tag is
pushed. It performs these gates:

1. Fetch the complete history and `origin/main`.
2. Reject the tag unless its commit is reachable from `origin/main`.
3. Verify that the tag version matches `pyproject.toml`.
4. Run the full test suite.
5. Build wheel and source artifacts.
6. Create the GitHub Release.

Therefore a release must follow this sequence:

```text
beta accepted -> main updated -> version/changelog updated -> CI green
               -> tag pushed -> release workflow
```

Never create a release tag directly on `develop` or `alpha`.

## Code versus documentation synchronization

New implementation code is pushed to `develop` and, when appropriate, to
`alpha`. `main` and `beta` may receive documentation, workflow configuration,
roadmap, issue-management, and release-policy changes without receiving
unfinished provider code. A documentation-only cherry-pick must be explicit;
never merge the full `develop` branch into `main` or `beta` by habit.

## Project board behavior

- `Todo`: scoped but not started.
- `In Progress`: actively implemented or being validated.
- `Review`: Pull Request, evidence, or release review is pending.
- `Blocked`: a decision, permission, fixture, or external dependency is missing.
- `Done`: implementation, tests, docs, privacy/migration review, CI, and
  Issue/Roadmap metadata are complete.

The ChatGPT Alpha validation Issue remains open until real sanitized evidence
exists. The final MVP Issue must not be closed merely because synthetic tests
pass.

## Failure handling

- CI failure: fix the source branch or Pull Request; do not promote.
- Alpha compatibility failure: record the format observation and add a
  minimal synthetic regression fixture on `develop`, then promote again.
- Beta regression: return the fix to `develop`, repeat Alpha validation if the
  provider contract changed, and recut Beta.
- Release workflow rejection: inspect branch ancestry, version/tag equality,
  and CI before creating a new tag.
