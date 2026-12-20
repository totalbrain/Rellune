# Contributing to Rellune

Thank you for helping build a privacy-aware, provider-independent archive for
AI conversation histories.

Start with the short [Contributor Quickstart](CONTRIBUTOR-QUICKSTART.md).
The full branch, documentation, tests, and automation policy is in
[Branch and Documentation Governance](docs/development/BRANCH-AND-DOCUMENTATION-GOVERNANCE.md).

## Before opening work

1. Read the [product definition](docs/product/Product-Definition.md),
   [architecture decisions](docs/decisions/), and
   [development lifecycle](docs/DEVELOPMENT-LIFECYCLE.md).
2. Search existing Issues and use the GitHub Project board.
3. Keep personal exports, secrets, tokens, and real user data out of the
   repository. Use synthetic or demonstrably sanitized fixtures only.
4. For a behavior, schema, developer-procedure, or workflow change, update
   affected tests/configuration/documentation in the same PR, or explicitly
   record why no corresponding change is required.

## Local development

```text
python -m venv .venv
.venv\\Scripts\\activate
python -m pip install --upgrade pip
python -m pip install -e .
python -m unittest discover -s tests -v
python -m compileall -q rellune_importer tests
```

The current development baseline uses Python 3.11 or newer. Consult the
development plan and CI configuration for the tested version matrix.

## Pull requests

- Work from a short-lived branch based on `develop`.
- Use `feature/<short-name>`, `fix/<short-name>`, `test/<short-name>`,
  `docs/<short-name>`, or `chore/<short-name>`.
- Open the PR against `develop`; do not target `alpha`, `beta`, or `main`
  for normal contribution.
- External contributors should use Fork & Pull. Maintainers handle candidate
  promotion to `alpha` and future release branches.
- Keep commits focused and explain behavior, migration, security, and privacy
  impact.
- Do not add a provider-specific field to the canonical model without an ADR.
- Do not introduce HTTP, MCP, A2A, hosted multi-tenancy, or UI framework
  dependencies without a documented product decision.
- Ensure applicable CI checks are green, resolve review threads, and include a
  concise test/validation summary.

## Documentation is part of engineering

Documentation includes product and architecture contracts, schemas, ADRs,
debugging/runbooks, development discipline, contribution rules, CI/CD
workflows, and release procedures. A change to any of these can affect code
and delivery behavior. Review those effects explicitly; do not treat a
workflow or process change as a harmless text-only edit.
