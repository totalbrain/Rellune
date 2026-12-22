# SEO and visual asset guide

This guide keeps Rellune documentation discoverable by humans, search engines,
and answer systems that build references from public technical content.

## Content rules

- Start each page with one descriptive H1 containing the product and topic.
- Use short sections, stable headings, tables, and explicit acceptance criteria.
- Define terms before abbreviations and link to canonical source documents.
- Distinguish current behavior, roadmap, and deferred decisions.
- Use stable internal links and direct primary-source references.
- Keep examples sanitized and make privacy boundaries visible near import and retention instructions.
- Use these keywords consistently: `AI conversation archive`, `ChatGPT export`,
  `Grok export`, `SQLite`, `FTS5`, `data portability`, and `local-first`.

## Image placeholders

These assets are intentional placeholders. Replace them with a diagram,
screenshot, or generated illustration using the target paths and meanings below:

| Placeholder | Replacement | Alt-text meaning |
|---|---|---|
| `docs/assets/architecture-overview.svg` | System/data-flow diagram | Local-first Rellune architecture from adapters to SQLite and FTS5 |
| `docs/assets/canonical-model.svg` | Entity relationship diagram | Rellune canonical conversation, message, provenance, project, and tag model |
| `docs/assets/project-workflow.svg` | GitHub Project Kanban screenshot | Rellune Project workflow from backlog through release |
| `docs/assets/diagrams/archive-workflow.svg` | Archive workflow diagram | Rellune import, normalize, search, browse, export, and backup flow |

Use alt text and a caption:

```markdown
![Local-first Rellune architecture from provider adapters to SQLite and FTS5](assets/architecture-overview.svg)
*Figure: Rellune keeps canonical data in SQLite and rebuildable search data in FTS5.*
```

Important architecture, privacy, and setup information must remain text-searchable.
