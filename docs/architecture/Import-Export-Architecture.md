# Rellune — Import and Export Architecture

**Status:** Current baseline
**Decision status:** Baseline for MVP implementation; adapters implemented in stage 4

## Pipeline

```text
Input archive
  -> format detection
  -> provider adapter
  -> structural validation
  -> normalization
  -> provenance and warning capture
  -> duplicate detection
  -> persistence and indexing
```

![Rellune import and search flow: import, normalize, canonical storage, indexing, search, browse, export, and backup](../assets/diagrams/import-search-flow.svg)

*Figure: Conceptual Rellune import and search workflow.*

The pipeline should process large archives incrementally and isolate provider-specific parsing behind an adapter contract.

## Adapter responsibilities

Each adapter must identify the provider and format, parse source records, map conversations/messages/artifacts, preserve source references, emit warnings for unsupported data, and provide representative sanitized fixtures and failure cases.

An adapter must not directly write search indexes or contain project/tag business rules.

## Validation and error handling

Validation has three levels:

1. File and format validation.
2. Structural validation of provider records.
3. Semantic validation of normalized entities and relationships.

Recoverable record errors should be reported and isolated where possible. Fatal archive-level errors must stop safely without partial silent success. Every import produces a summary containing counts, warnings, failures, and the import identity.

## Idempotency and duplicates

An import run receives a stable identity. Duplicate detection should prefer provider, source identifier, and source fingerprint, with deterministic fallbacks when source IDs are missing. Re-running the same archive must not create silent duplicates.

## Export

The MVP exports a versioned, provider-independent archive containing canonical records, provenance, relationships, and an explicit loss report. Export must not claim provider-native round-trip compatibility unless an adapter supports it. A re-import test should verify deterministic behavior and document intentional loss.

## Privacy

Raw source retention is controlled by an explicit policy. Personal exports and secrets remain outside the repository. Deletion behavior must cover canonical records, indexes, retained source data, and derived artifacts according to that policy.
