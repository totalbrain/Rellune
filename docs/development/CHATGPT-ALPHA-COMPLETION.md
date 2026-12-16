# ChatGPT Alpha completion plan

This document turns ChatGPT export uncertainty into a measurable completion
gate. “100% ChatGPT support” means loss-aware, tested handling of the observed
export families and explicit warnings for anything the source does not expose;
it does not mean that OpenAI has published a permanent schema guarantee.

## Current implementation

- Mapping/tree conversations are normalized with parent links and inferred
  children.
- Root sentinels, branches, unknown roles, timestamps, content parts, asset
  pointers, optional manifests, and unknown fields are preserved or warned.
- ChatGPT-shaped directory imports are supported by the CLI.
- The provider-neutral `virtual` adapter is available for pipeline and service
  regression tests.
- Current local suite: 16 passing tests.

## Open ambiguities to resolve

| Area | Required evidence | Completion result |
| --- | --- | --- |
| Export envelope and shards | Current ZIP plus any numbered conversation files | Detect all conversation sources; never silently ignore a shard |
| Mapping graph | Regeneration/editing sample with multiple branches | Preserve every node, parent, child, root sentinel, orphan, and active path |
| Roles and message states | User, assistant/model, system, tool, thought/reasoning recap, unknown | Preserve raw role and status; normalize only with a warning |
| Content parts | Text, image, file, link, code, unknown multimodal parts | Canonical part plus raw preservation and warning where needed |
| Assets and Library | Export containing library records, pointers, `.dat` files, and missing assets | Match references safely and report missing/unresolved assets |
| Timestamps | Fractional epoch, null, malformed, and timezone variants | Preserve raw value and derive a deterministic ISO representation |
| Optional datasets | Non-empty manifests, sites, sectioned/group/ads datasets | Import or explicitly report unsupported datasets with counts |
| Viewer parity | `index.html`/`chat.html` compared with JSON | Record discrepancies; JSON remains authoritative only when evidence supports it |
| Privacy and safety | Secret-like content, traversal names, malformed JSON, SQL metacharacters | No message/secret logging, safe paths, parameterized queries, rollback |

## Required validation set

1. Keep the original ZIP private and create a redacted local working copy.
2. Record SHA-256 hashes, filenames, byte sizes, and structural counts only.
3. Run import through `virtual` for provider-neutral regression behavior.
4. Run the same sanitized sample through `chatgpt` and compare counts, IDs,
   parent links, warnings, content kinds, assets, and provenance.
5. Run `validate`, search, browse, export, rebuild, duplicate re-import,
   mid-import rollback, backup/restore, migration, and retention checks.
6. Add a minimal synthetic fixture for every newly discovered format case.
7. Repeat with at least one branch-heavy, multimodal, asset-bearing, and
   optional-dataset sample.
8. Attach only the report, hashes, counts, warnings, and decisions to the
   private/local work record; never publish message text or raw exports.

## Alpha exit criteria

- Every row in the ambiguity table has evidence or an explicit limitation.
- No P0 compatibility, privacy, rollback, or data-loss issue remains open.
- ChatGPT adapter and virtual reference contract tests pass in CI.
- Deterministic export hashes are stable for the accepted sanitized fixtures.
- The limitation report and capability matrix are updated.
- Issue #13 records `ready` or `ready with limitations` for ChatGPT.

Only then should the ChatGPT implementation move from `alpha` to `beta`.
Grok remains a separate MVP gate and is not silently declared complete by this
ChatGPT promotion.
