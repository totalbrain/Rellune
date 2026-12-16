# ChatGPT Export Format Forensics

## Purpose and evidence policy

This document describes the observable structure and contents of a ChatGPT data export for the ChatBus import and mapping project. It separates confirmed observations from community reports and unresolved assumptions. It also defines the samples and export scenarios required to resolve each ambiguity.

Date prepared: 2026-12-17

Evidence levels:

- Confirmed in the real export: observed in the user's export and the Deep Inspection reports.
- Confirmed in code/tests: exercised by the ChatBus adapter and regression fixtures.
- Community-reported: observed in public tools or discussions, but not an official OpenAI contract.
- Unresolved: requires another export or a controlled test.

## 1. What OpenAI officially documents

OpenAI describes a ChatGPT export as a ZIP containing chat history and other relevant account data. The current official guide says that a recent ZIP normally contains index.html as an export viewer and data files, including conversation JSON. Earlier exports may contain chat.html instead. The viewer processes the files locally in the browser and does not modify the original files.

Official source: [Exporting your ChatGPT history and data](https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data)

Eligible personal accounts can request an export from Settings → Data controls → Export data or through the Privacy Portal. Self-service export may not be available for Business, Enterprise, or Healthcare workspaces; Edu availability depends on administrator settings.

Official source: [Data controls in ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt)

When an export appears incomplete, OpenAI recommends checking the correct account and workspace, requesting another export through the Privacy Portal, and contacting Support with missing-data details, approximate dates, and whether the data is still visible in ChatGPT or Codex. Deleted chats cannot be restored through an export.

Official source: [Privacy Center in ChatGPT](https://help.openai.com/en/articles/20001488-privacy-center-in-chatgpt)

OpenAI does not publish a complete, stable, versioned public schema for every JSON dataset, mapping field, content.parts variant, asset reference, or index.html implementation. Field names and meanings must therefore be validated against each generation of real exports.

## 2. Evidence from the real export inspected

The user's export was inspected with Inspect-ChatGPT-Export-Deep.ps1:

| Metric | Observed value |
|---|---:|
| Files | 17 |
| JSON files | 9 |
| Conversations | 5 |
| Mapping nodes | 49 |
| Nodes containing a message | 44 |
| Reconstructed graph edges | 44 |
| library_files records | 6 |
| .dat files | 6 |
| Scan errors | 0 |
| index.html size | 17,644,190 bytes |

The 49 mapping nodes do not equal 44 importable messages. Some nodes are root sentinels or message-less stubs and must not be inserted as fake canonical messages.

## 3. Observed export files

| File | Observed role | Mapping status |
|---|---|---|
| conversations.json | Main conversation collection and message mapping | Primary current source |
| library_files.json | Library records, names, types, sizes, and file identifiers | Asset association source |
| conversation_asset_file_names.json | Asset-name associations | Requires more samples |
| export_manifest.json | Export-level manifest | Completeness and omission evidence |
| sites/export_manifest.json | Sites-related manifest | Exact semantics unresolved |
| user.json | Account information | Sensitive; minimize retention |
| user_settings.json | User settings | Sensitive and version-dependent |
| ads.json | Ads-related data | Exact semantics unresolved |
| sectioned_conversations.json | Empty array in the inspected export | Test with a non-empty sample |
| index.html | Local export viewer | Requires bounded structural inspection |
| THIRD_PARTY_NOTICES.txt | Third-party license notices | Not conversation data |
| file_*.dat | Opaque binary or asset files | Correlate with JSON and Library records |

Do not assume that every export has only one conversations.json. Community tools have reported sharded exports with names such as conversations-000.json and conversations-001.json. This is not an official OpenAI contract and should be implemented as detection plus reporting, not as an unconditional assumption.

Community source: [Decoding exported data](https://community.openai.com/t/decoding-exported-data-by-parsing-conversations-json-and-or-chat-html/403144?page=2)

## 4. conversations.json structure

In the inspected export, the file root is an array of conversation objects:

~~~json
[
  {
    "id": "conversation-id",
    "title": "Conversation title",
    "create_time": 1792497500.168,
    "update_time": 1792499162.635,
    "mapping": {
      "node-id": {
        "id": "node-id",
        "parent": "parent-node-id",
        "children": ["child-node-id"],
        "message": {}
      }
    },
    "current_node": "node-id",
    "default_model_slug": "...",
    "metadata": {}
  }
]
~~~

Both id and conversation_id should be accepted. Unknown fields must not be discarded; retain them in source extensions or raw evidence.

### Conversation-level fields

| Field | Likely meaning | Status |
|---|---|---|
| id / conversation_id | Conversation identifier | Confirmed |
| title | Display title | Confirmed |
| create_time | Creation time, apparently fractional epoch seconds | Confirmed |
| update_time | Last update time | Confirmed |
| mapping | Message-node graph | Confirmed |
| current_node | Current or active path node | Reported; requires controlled testing |
| default_model_slug | Model identifier/slug | Seen in previous schemas |
| gizmo_id | Possible custom GPT or Project identifier | Community observation; not official |
| is_archived / is_starred | Conversation state | Requires a suitable export |
| metadata | Conversation-level metadata | Version-dependent |
| plugin_ids / voice / conversation_origin | Capability or origin information | Seen in earlier user code; requires confirmation |

## 5. Mapping and graph reconstruction

mapping must not be read as a flat chronological list. Each key is normally a node identifier, and its value may contain parent, children, and message.

### Roots

The real export contained client-created-root in a parent field. This is a graph sentinel, not a real message.

- A node whose parent is client-created-root is a graph root.
- The sentinel itself must not be inserted into the messages table.
- A message-less root node should be retained as graph evidence.
- A root stub and the first user message may both appear as roots in structural reports.

### Parent and children

Two kinds of evidence must be distinguished:

1. Explicit children: a link recorded in the source node.
2. Reconstructed children: a relationship rebuilt by grouping all nodes by parent.

Some generations may omit or incompletely populate children; parent pointers should therefore be the primary reconstruction source. Community format notes report the same difference for newer exports.

Community source: [convoviz export-format notes](https://github.com/mohamed-chs/convoviz/blob/main/docs/dev/export-format.md)

### Branches and active path

A conversation can contain multiple branches, for example after regeneration or editing. Retain two outputs:

- Complete graph: all messages and branches for archival and recovery.
- Active path: the path from current_node back to the root for reconstructing the likely UI-visible version.

Sorting only by timestamp destroys branch information.

## 6. Message structure

Observed message pattern:

~~~json
{
  "id": "message-id",
  "author": {
    "role": "user | assistant | system | tool | ..."
  },
  "create_time": 1792497500.168,
  "update_time": 1792497500.5,
  "content": {
    "content_type": "text | multimodal_text | thoughts | reasoning_recap | ...",
    "parts": ["text or structured object"]
  },
  "status": "...",
  "recipient": "...",
  "channel": "...",
  "metadata": {},
  "parent": "parent-message-or-node-id"
}
~~~

The real export contained user and assistant roles, as well as thoughts and reasoning_recap content types. Their presence does not imply access to hidden chain-of-thought; it only means that the export contains records with those content types. Preserve the raw records without making stronger claims.

Role must be read from message.author.role, not from text heuristics. Preserve unknown roles and produce a warning. Converting model to assistant is only acceptable under an explicit policy, and the original value must remain available.

The inspected export used fractional epoch seconds. Preserve the raw value without rounding and store a derived ISO-8601 representation separately. Do not replace the raw timestamp with a display timezone.

Status, recipient, channel, and metadata are important for identifying tool routes, system messages, and tool results. Even when the canonical model has no dedicated column, retain the raw record and metadata in extensions/provenance.

## 7. content and content.parts

content.parts is not guaranteed to be a homogeneous string array:

| Type | Example | Recommended mapping |
|---|---|---|
| text | String | ContentPart(kind=text) |
| multimodal_text | Mixed strings and objects | Multiple independent content parts |
| image_asset_pointer | Object with pointer and MIME | image plus asset metadata |
| asset_pointer | File pointer | file or unknown until MIME is known |
| thoughts | Non-text structure | unknown with raw preservation |
| reasoning_recap | Summary/reasoning structure | unknown with raw preservation |
| Code-like object | Language and text | code when evidence is sufficient |
| Link-like object | URL or reference | link when evidence is sufficient |

Text and assets in the same message must not be flattened into one string. Preserve part order, original type, pointer, MIME, and the raw object.

## 8. Attachments, Library, and .dat files

The real export contained a pointer similar to:

~~~text
sediment://file_000000003f608211aa20c0f0d49bd6ef
~~~

The identifier could be correlated with a physical .dat file and a library_files.json record. However, not every .dat file was directly linked to a message.

Association confidence should be explicit:

- Confirmed-in-message: the pointer appears inside content.parts.
- Confirmed-name-match: the Library identifier/name matches a physical file.
- Heuristic-size-match: only size or another weak signal matches.

A missing direct association does not mean that a file is unused. A discussion in the OpenAI Developer Community reported Library records present in JSON while corresponding physical files were absent from the ZIP. This is not confirmation of universal official behavior, but it is sufficient reason to record missing references and compare multiple exports.

Community source: [Missing Library Files After ChatGPT Data Export](https://community.openai.com/t/missing-library-files-after-chatgpt-data-export/1392791)

## 9. index.html and chat.html

OpenAI identifies index.html as the export viewer and notes that older exports may contain chat.html. These files are important, but they are not automatically the canonical raw message source.

In the real export:

- The title was Your Privacy Export.
- An element with id="root" was observed.
- The file was approximately 17 MB.
- Large JavaScript/React content occupied a substantial part of the file.
- Regex scanning over raw text produced false positives.
- Counts of words such as conversation or message cannot be treated as message counts.

Recommended method:

1. Treat HTML first as a local viewer and resource loader.
2. Record scripts, styles, assets, and embedded data separately.
3. If embedded JSON or application state is found, record its exact location and confidence.
4. Do not use raw Regex counts as message counts.
5. Preserve discrepancies between HTML and conversations.json in a discrepancy report.

## 10. Manifests and user data

Manifest files help answer:

- Which files were included in the export?
- Were omissions or redactions recorded?
- What version or request time is present?
- Was an incomplete corpus declared?
- Did the data come from multiple parts or services?

user.json and user_settings.json are sensitive. In ChatBus:

- redact email, birth data, and personal identifiers from AI-facing reports;
- retain only fields needed for mapping;
- keep raw data outside a public archive under an explicit retention policy;
- use hashes and filenames for integrity where values are not needed.

## 11. Unresolved questions and required samples

| Question | Required sample or scenario |
|---|---|
| Is current_node the UI path or simply the last node? | A conversation with regeneration and multiple branches |
| Are children omitted in newer generations? | Two exports of the same conversation at different dates |
| How do node IDs and message IDs differ? | A conversation where node and message identifiers differ |
| What does gizmo_id identify? | One normal chat, one custom GPT, and one Project |
| How complete are Library assets? | Settings export and Privacy Portal export from the same account |
| Which pointer formats exist? | User image, PDF, text file, and generated image |
| What do thoughts and reasoning_recap represent? | A conversation using a feature/model that emits these types |
| How are tool routes represented? | Web, code interpreter, file search, and connector usage |
| How are voice data and transcripts related? | Advanced Voice with multiple audio segments |
| How do chat.html and index.html differ? | One old-format and one current-format export |
| Can conversations be sharded? | An export containing numbered conversation shards |
| Where is Project metadata stored? | An account with multiple Projects and Project files |
| How do deleted, archived, and temporary chats differ? | A controlled comparison of all four states |
| What are the roles of sectioned, group, ads, and sites datasets? | An export in which those files are non-empty |

## 12. Recommended test matrix

A production-grade Mapper should be tested against:

1. Small text-only conversation: one user and one assistant message.
2. Branching conversation: regeneration, editing, and multiple leaves.
3. Multimodal conversation: text, image, PDF, and an unknown file.
4. Tool-heavy conversation: web, code interpreter, and file search.
5. Project/GPT conversation: a Project chat and a custom GPT chat.
6. Voice conversation: transcript plus audio segments.
7. Old format: export containing chat.html.
8. Current format: export containing the new viewer and manifests.
9. Large/sharded export: multiple conversation files.
10. Missing assets: pointer exists but physical file is absent.
11. Privacy Portal comparison: the same account exported through both routes.
12. Workspace variation: personal, eligible Edu, and managed workspace where available.

For every scenario, record ZIP and JSON hashes, filenames and sizes, conversation/node/message/asset counts, root/leaf/orphan/unresolved-parent counts, roles and content types, missing identifiers, viewer/JSON discrepancies, warnings, errors, import results, validation, duplicate re-import, and re-export results.

## 13. Required sanitized sample

A useful sanitized sample is:

~~~text
sample-export/
  conversations.json
  library_files.json
  conversation_asset_file_names.json
  export_manifest.json
  sites/export_manifest.json
  index.html or chat.html
  several small assets using the same identifiers
  sample-inventory.csv
~~~

During sanitization:

- replace text, email addresses, names, private URLs, and tokens;
- preserve keys, types, parent/children, part counts, and MIME types;
- replace identifiers deterministically so associations remain testable;
- preserve at least one present pointer and one missing pointer;
- keep structural identifiers consistent across two exports intended for comparison.

## 14. Contacting OpenAI and the developer community

### Official Support

For missing files, incomplete exports, or schema questions, use the chat bubble on help.openai.com. Include a clear description, reproduction steps, timestamps with timezone, plan/workspace, counts, hashes, and a redacted sample. Never send passwords or one-time codes.

Official source: [How can I contact support?](https://help.openai.com/en/articles/6614161-how-can-i-contact-support)

Suggested message:

~~~text
Subject: ChatGPT data export completeness / schema question

Account/workspace type:
Export route: ChatGPT Settings or Privacy Portal
Export request date and timezone:
Archive SHA-256:

Observed issue:
- conversations.json count:
- mapping node count:
- library_files count:
- physical asset count:
- missing references:
- whether the data is still visible in ChatGPT/Codex:

Questions:
1. Is this omission expected?
2. Is the export format versioned?
3. Which file is authoritative for conversations and assets?
4. Can missing data be re-exported or recovered?
~~~

### OpenAI Developer Community

For a public technical discussion, use [community.openai.com](https://community.openai.com/) under an appropriate ChatGPT, Bugs, or Feature Requests category. Do not publish private data. Share only counts, hashes, field names, synthetic samples, and a Support case number where appropriate.

Useful discussions:

- [Decoding exported data](https://community.openai.com/t/decoding-exported-data-by-parsing-conversations-json-and-or-chat-html/403144?page=2)
- [Missing Library Files](https://community.openai.com/t/missing-library-files-after-chatgpt-data-export/1392791)
- [Exporting by Projects](https://community.openai.com/t/exporting-chatgpt-history-can-you-please-add-exporting-by-projects-option/1387508)

These discussions are community evidence, not an official OpenAI schema contract.

### GitHub and community projects

For parser comparisons and format-change tracking:

- [chatgpt-conversation-export format notes](https://github.com/ThierryAbalea/chatgpt-conversation-export/blob/main/docs/format.md)
- [convoviz export-format notes](https://github.com/mohamed-chs/convoviz/blob/main/docs/dev/export-format.md)
- [chatgpt-export-reader](https://github.com/marelucent/chatgpt-export-reader/blob/main/convert.py)

These sources are useful for discovering version differences, but must be compared with real exports and official sources.

## 15. ChatBus architecture decision

The Mapper should keep four layers separate:

1. Raw evidence: original record, source path, and hash.
2. Structural graph: node, parent, child, root sentinel, current node, and branch.
3. Canonical message: role, timestamp, content parts, and canonical parent ID.
4. Loss report: warning, unknown field, missing asset, unresolved parent, and heuristic association.

No parser should destroy branches by sorting only by time. No .dat file should be deleted or declared unused merely because its name is opaque. No index.html should be converted into a message list with simple Regex. No unknown field should be discarded without raw evidence.

## 16. Final conclusion

For the real export inspected here, conversations.json is the strongest structural source for conversations and message graphs. index.html is a viewer and a secondary source for display/comparison. library_files.json and .dat files are essential for asset association. Manifests are important for completeness and omission analysis. User and settings files are sensitive and version-dependent.

The export is not a fully documented, public, versioned API contract. The correct goal is an evidence-driven, schema-tolerant, loss-aware parser that preserves raw data, reports uncertainty, measures completeness, and produces a regression report for every new export.

