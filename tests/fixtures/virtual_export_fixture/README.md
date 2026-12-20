# Provider-neutral virtual export fixture

This folder is a fully synthetic, safe-to-publish approximation of the
minimum export dataset for provider-neutral development. It contains no real
account data, message text, identifiers, URLs, or binary assets, and it is not
owned by or modeled as a fixture for any specific provider.

The current CLI reads these files when importing a directory:

- `conversations.json` — primary conversation and mapping/message data.
- `library_files.json` — optional Library/file metadata.
- `export_manifest.json` — optional export-level metadata.
- `conversation_asset_file_names.json` — optional conversation-to-asset hints.
- `sites/export_manifest.json` — optional nested manifest.

`index.html`, `chat.html`, and `assets/virtual-file-001.dat` are included as
generic reference artifacts because source archives may contain viewers and
opaque asset files. The current importer records metadata about them only when represented
in the JSON datasets; it does not parse HTML or binary asset contents yet.

Run the provider-neutral import from the repository root:

```powershell
python -m rellune_importer.cli --database virtual-fixture.sqlite3 import virtual tests/fixtures/virtual_export_fixture
```
