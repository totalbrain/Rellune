# Provider-neutral development flow

Rellune now has a `ReferenceFixtureAdapter` reference implementation. It uses
an independent generic graph/message fixture contract and emits canonical data
under the independent provider key `virtual`. This gives the pipeline,
persistence, search, export, backup, restore, migration, and recovery tests a
stable provider-neutral target.

## Adapter boundaries

- `Adapter` is the provider contract: parse input into canonical conversations
  and provenance records.
- `ReferenceFixtureAdapter` is the development reference and regression target;
  `VirtualProviderAdapter` is retained only as a compatibility alias.
- `ChatGPTAdapter` is the first real provider implementation and is validated
  against sanitized exports in Alpha.
- `GrokAdapter` remains the second MVP provider and is validated after the
  ChatGPT Alpha gate.
- Provider-specific parsing must not leak into persistence, search, export,
  retention, or recovery services.

## Branch flow

| Branch | Allowed work | Exit condition |
| --- | --- | --- |
| `develop` | Adapter code, canonical model changes, tests, fixtures, and integrations | Contract tests, local tests, and review pass |
| `alpha` | ChatGPT provider completion and real sanitized export validation | ChatGPT Alpha checklist is complete and limitations are documented |
| `beta` | Feature-frozen ChatGPT candidate and release evidence | No unresolved P0/P1 compatibility blocker; CI and release checklist pass |
| `main` | Published docs, release metadata, and validated release snapshots | Release is explicitly approved and tagged |

Existing code remains in the public branch history. The restriction means new
implementation code is developed on `develop`, promoted to `alpha`, and is not
directly published to `main` or `beta` before its gate passes. Documentation,
roadmap, issue metadata, and configuration may be synchronized to `main` and
`beta` without promoting unfinished provider code.

## Virtual provider command

The virtual provider is available for local contract and CLI tests:

```powershell
python -m rellune_importer.cli --database virtual.sqlite3 import virtual fixture.json
```

It may also read a provider-neutral export directory containing a
`conversations.json` collection and optional datasets. The resulting records
have `provider = "virtual"` and preserve the source adapter and contract
metadata.
