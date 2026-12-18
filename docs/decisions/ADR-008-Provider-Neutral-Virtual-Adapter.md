# ADR-008: Provider-neutral virtual adapter

**Status:** Accepted
**Date:** 2026-12-17

## Decision

Rellune development will target a provider-neutral `Adapter` contract and a
`ReferenceFixtureAdapter` reference implementation. The reference adapter
the current ChatGPT-shaped fixture language but emits canonical records under
the independent provider identity `virtual`.

The ChatGPT adapter is promoted to Alpha for real sanitized export validation.
It is not promoted to Beta or declared the final MVP until its evidence gate
passes. Grok remains a separate provider and final MVP gate.

## Why

Provider formats change independently from the canonical archive and service
layers. Binding every development test to a live provider format makes
regressions slower to diagnose and encourages provider-specific logic in
persistence, search, export, and recovery.

The reference fixture adapter gives the project a deterministic contract target while
preserving a traceable relationship to the current ChatGPT parser.

## Consequences

- New service and pipeline tests should prefer `virtual` unless they explicitly
  test a provider mapping.
- ChatGPT-specific tests must remain in the ChatGPT adapter suite and use
  sanitized or synthetic fixtures.
- Provider metadata and provenance must identify the source adapter.
- `develop` receives implementation code; `alpha` receives ChatGPT validation;
  `beta` receives only accepted candidates; `main` receives approved releases
  and synchronized documentation.
- “100% ChatGPT support” means evidence-backed handling plus explicit
  limitations, not an unconditional promise about an undocumented upstream
  schema.
