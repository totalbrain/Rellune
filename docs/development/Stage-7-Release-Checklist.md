# Stage 7 — Release checklist

**Status:** Complete for the alpha technical preview; MVP release gate remains open

## Verified

- [x] ChatGPT and Grok import through provider-isolated adapters.
- [x] Duplicate-safe persistence with import-run summaries.
- [x] Lifecycle-safe FTS5 search, browse, and rebuild.
- [x] Account-scoped projects and tags with searchable filters.
- [x] Deterministic canonical export format `1.0` with `loss_report`.
- [x] Canonical/index deletion and local SQLite backup.
- [x] Backup restore through SQLite's online backup API.
- [x] Schema migration record advanced to version 3.
- [x] Managed retention is opt-in, hash-addressed, size-limited, and path-safe.
- [x] Malformed archive rollback leaves no partial canonical data.
- [x] Large synthetic fixture: 200 conversations, 1,000 messages.
- [x] Test suite passes with 13 tests.
- [ ] Import and validate representative sanitized ChatGPT exports supplied outside the repository.
- [ ] Import and validate representative sanitized Grok exports supplied outside the repository.
- [ ] Compare preservation, warnings, timestamps, branches, artifacts, and duplicate behavior against source exports.
- [ ] Approve the MVP readiness decision with evidence from both providers.
- [x] Windows installer build is defined for tagged releases and includes a SHA-256 checksum.

## Operational boundaries

- Real personal exports remain outside the repository and must be sanitized
  before becoming fixtures.
- The default importer does not retain raw input; retention is explicit through
  the CLI or repository API.
- The local account is the MVP isolation boundary; hosted multi-tenancy is out
  of scope.
- FTS5 and exports are derived data and can be rebuilt or regenerated.
- The next release should add benchmark thresholds for larger archives and a
  documented backup rotation policy.
