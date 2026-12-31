# Contributing to Rellune

Thank you for helping build a privacy-aware, provider-independent archive for
AI conversation histories.

## Before opening work

1. Read the [product definition](docs/product/Product-Definition.md),
   [architecture decisions](docs/decisions/), and
   [development lifecycle](docs/DEVELOPMENT-LIFECYCLE.md).
2. Search existing issues and use the GitHub Project board.
3. Keep personal exports, secrets, tokens, and real user data out of the
   repository. Use synthetic or sanitized fixtures only.
4. For a behavior or schema change, add or update tests and documentation in
   the same pull request.

## Local development

```text
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -e .
python -m unittest discover -s tests -v
python -m compileall -q rellune_importer tests
```

The project has no runtime dependency beyond Python's standard library. Python
3.11 or newer is required.

## Pull requests

- Branch from `develop` using `feature/<short-name>`, `fix/<short-name>`, or
  `docs/<short-name>`.
- Keep commits focused and explain migration or privacy impact.
- Do not add a provider-specific field to the canonical model without an ADR.
- Do not introduce HTTP, MCP, A2A, hosted multi-tenancy, or UI framework
  dependencies without a documented product decision.
- Ensure CI is green and include a concise test summary.
