#!/usr/bin/env bash
set -Eeuo pipefail

# Rellune GitHub bootstrap.
# Run after: gh auth login -h github.com
# Usage: MAKE_PUBLIC=1 ./scripts/github/bootstrap-project.sh

REPO="${REPO:-totalbrain/rellune}"
OWNER="${OWNER:-${REPO%%/*}}"
PROJECT_TITLE="${PROJECT_TITLE:-RellunePrj}"
MAKE_PUBLIC="${MAKE_PUBLIC:-0}"
WIKI_ENABLED="${WIKI_ENABLED:-1}"

need() { command -v "$1" >/dev/null 2>&1 || { echo "Missing command: $1" >&2; exit 1; }; }
need gh
need jq
need git

gh auth status >/dev/null
gh auth setup-git >/dev/null 2>&1 || true

echo "Configuring repository metadata: $REPO"
if [[ "$MAKE_PUBLIC" == "1" ]]; then
  gh repo edit "$REPO" --visibility public --accept-visibility-change-consequences
fi
if [[ "$WIKI_ENABLED" == "1" ]]; then
  gh repo edit "$REPO" --enable-issues --enable-projects --enable-wiki \
    --description "Local-first, privacy-aware AI conversation archive for ChatGPT and Grok exports" \
    --homepage "https://github.com/$REPO"
else
  gh repo edit "$REPO" --enable-issues --enable-projects \
    --description "Local-first, privacy-aware AI conversation archive for ChatGPT and Grok exports" \
    --homepage "https://github.com/$REPO"
fi

for topic in ai-conversation-archive chatgpt-export grok-export sqlite fts5 data-portability local-first privacy open-source python; do
  gh repo edit "$REPO" --add-topic "$topic" || true
done

echo "Creating or updating labels"
create_label() {
  local name="$1" color="$2" description="$3"
  gh label create "$name" --repo "$REPO" --color "$color" --description "$description" --force >/dev/null || true
}
create_label "type:feature" "a2eeef" "New capability"
create_label "type:bug" "d73a4a" "Reproducible defect"
create_label "type:task" "cfd3d7" "Implementation task"
create_label "type:docs" "0075ca" "Documentation"
create_label "type:security" "b60205" "Security or privacy"
create_label "VISION" "5319e7" "Strategic product direction and principles"
create_label "CAPABILITY" "1d76db" "Defined product or system capability"
create_label "area:import" "5319e7" "Provider import and normalization"
create_label "area:persistence" "5319e7" "Canonical storage and migrations"
create_label "area:search" "5319e7" "Search and browse"
create_label "area:organization" "5319e7" "Projects and tags"
create_label "area:export" "5319e7" "Export and portability"
create_label "area:privacy" "5319e7" "Retention and deletion"
create_label "area:cli" "5319e7" "CLI and local runtime"
create_label "area:ci" "5319e7" "CI and release automation"
create_label "priority:P0" "b60205" "Immediate"
create_label "priority:P1" "d93f0b" "Next release"
create_label "priority:P2" "fbca04" "Planned"
create_label "priority:P3" "0e8a16" "Later"
create_label "stage:7.1" "1d76db" "Release hardening"
create_label "stage:8" "1d76db" "Product MVP"
create_label "stage:9" "1d76db" "Provider expansion"
create_label "stage:10" "1d76db" "Knowledge features"
create_label "needs decision" "ededed" "Requires product or architecture decision"
create_label "good first issue" "7057ff" "Suitable for a new contributor"
create_label "help wanted" "008672" "Community contribution welcome"

echo "Creating milestones"
create_milestone() {
  local title="$1" description="$2"
  local exists
  exists="$(gh api "repos/$REPO/milestones?state=all&per_page=100" --paginate --jq ".[] | select(.title == \"$title\") | .number" | head -n1 || true)"
  if [[ -z "$exists" ]]; then
    jq -n --arg title "$title" --arg description "$description" \
      '{title:$title, description:$description, state:"open"}' |
      gh api --method POST "repos/$REPO/milestones" --input - >/dev/null
  fi
}
# Keep the first milestone honest: the current implementation is an alpha
# technical preview until real sanitized ChatGPT and Grok exports pass the MVP gate.
legacy_milestone="$(gh api "repos/$REPO/milestones?state=all&per_page=100" --paginate --jq '.[] | select(.title == "v0.1.0 — Local MVP") | .number' | head -n1 || true)"
if [[ -n "$legacy_milestone" ]]; then
  gh api --method PATCH "repos/$REPO/milestones/$legacy_milestone" \
    -f title="v0.1.0 — Prototype baseline" \
    -f description="Alpha technical preview baseline. Real sanitized ChatGPT and Grok export validation is still required before claiming MVP readiness." >/dev/null
fi
create_milestone "v0.1.0 — Prototype baseline" "Alpha technical preview baseline. Real sanitized ChatGPT and Grok export validation is still required before claiming MVP readiness."
create_milestone "Stage 7.1 — Release hardening" "Benchmark thresholds, recovery gates, security checks, and operational documentation."
create_milestone "Stage 8 — Product MVP" "Local API, minimal UI, multi-archive support, and backup/retention UX."
create_milestone "Stage 9 — Provider expansion" "Adapter contracts, capability matrix, Claude, Gemini, and further providers."
create_milestone "Stage 10 — Knowledge features" "Traceable summaries, entities, semantic search, graph projections, and context packaging."

echo "Creating or locating project: $PROJECT_TITLE"
PROJECT_JSON="$(gh project list --owner "$OWNER" --format json --limit 100)"
PROJECT_NUMBER="$(jq -r --arg title "$PROJECT_TITLE" '.projects[]? | select(.title == $title) | .number' <<<"$PROJECT_JSON" | head -n1)"
if [[ -z "$PROJECT_NUMBER" || "$PROJECT_NUMBER" == "null" ]]; then
  PROJECT_JSON="$(gh project create --owner "$OWNER" --title "$PROJECT_TITLE" --format json)"
  PROJECT_NUMBER="$(jq -r '.number' <<<"$PROJECT_JSON")"
fi
echo "Project number: $PROJECT_NUMBER"

gh project edit "$PROJECT_NUMBER" --owner "$OWNER" --visibility PUBLIC \
  --description "Public roadmap and Kanban for Rellune: privacy-aware ChatGPT and Grok conversation archive, MVP validation, releases, and contributor work." \
  --readme "RellunePrj public Kanban for Rellune. Current status: alpha technical preview. Issue #13 is the MVP gate for representative sanitized ChatGPT and Grok export validation. Keep private source exports outside GitHub; track only counts, warnings, hashes, and compatibility observations. See the repository README and contribution guide." \
  >/dev/null || echo "Warning: could not configure project visibility/readme."

echo "Linking project to repository"
gh project link "$PROJECT_NUMBER" --owner "$OWNER" --repo "$REPO" >/dev/null 2>&1 || true

create_field() {
  local title="$1" data_type="$2" options="${3:-}"
  local existing
  existing="$(gh project field-list "$PROJECT_NUMBER" --owner "$OWNER" --format json --limit 100 | jq -r --arg title "$title" '.fields[]? | select(.name == $title) | .id' | head -n1)"
  if [[ -z "$existing" || "$existing" == "null" ]]; then
    if [[ -n "$options" ]]; then
      gh project field-create "$PROJECT_NUMBER" --owner "$OWNER" --name "$title" --data-type "$data_type" --single-select-options "$options" >/dev/null
    else
      gh project field-create "$PROJECT_NUMBER" --owner "$OWNER" --name "$title" --data-type "$data_type" >/dev/null
    fi
  fi
}
create_field "Priority" "SINGLE_SELECT" "P0,P1,P2,P3"
create_field "Stage" "SINGLE_SELECT" "7.1,8,9,10"
create_field "Area" "SINGLE_SELECT" "Import,Persistence,Search,Organization,Export,Privacy,CLI,CI,Docs"
create_field "Target" "SINGLE_SELECT" "Alpha preview,Stage 7.1 MVP validation,Stage 8,Stage 9,Stage 10"
create_field "Size" "SINGLE_SELECT" "XS,S,M,L,XL"

USER_ID="$(gh api user --jq '.id')"
create_view() {
  local name="$1" layout="$2" filter="$3"
  local existing
  existing="$(gh api "users/$USER_ID/projectsV2/$PROJECT_NUMBER/views" --jq ".views[]? | select(.name == \"$name\") | .id" 2>/dev/null | head -n1 || true)"
  if [[ -z "$existing" ]]; then
    jq -n --arg name "$name" --arg layout "$layout" --arg filter "$filter" \
      '{name:$name, layout:$layout, filter:$filter}' |
      gh api --method POST "users/$USER_ID/projectsV2/$PROJECT_NUMBER/views" --input - >/dev/null || \
      echo "Warning: could not create view $name; create it in the Project UI."
  fi
}
create_view "All work" "table" "is:issue"
create_view "Kanban" "board" "is:open"
create_view "Roadmap" "roadmap" "is:open"

echo "Adding repository issues to the project"
gh issue list --repo "$REPO" --state all --limit 100 --json url --jq '.[].url' |
while IFS= read -r issue_url; do
  [[ -z "$issue_url" ]] && continue
  gh project item-add "$PROJECT_NUMBER" --owner "$OWNER" --url "$issue_url" >/dev/null 2>&1 || true
done

echo "Assigning roadmap issues to stages and milestones"
assign_issue_metadata() {
  local title_query="$1" stage_label="$2" milestone="$3"
  local issue_number
  issue_number="$(gh issue list --repo "$REPO" --state all --search "${title_query} in:title" --limit 20 --json number,title --jq ".[] | select(.title | contains(\"$title_query\")) | .number" | head -n1 || true)"
  if [[ -n "$issue_number" ]]; then
    gh issue edit "$issue_number" --repo "$REPO" --add-label "$stage_label" --milestone "$milestone" >/dev/null || true
  fi
}
assign_issue_metadata "Stage 7.1" "stage:7.1" "Stage 7.1 — Release hardening"
assign_issue_metadata "Stage 8:" "stage:8" "Stage 8 — Product MVP"
assign_issue_metadata "Stage 9:" "stage:9" "Stage 9 — Provider expansion"
assign_issue_metadata "Stage 10:" "stage:10" "Stage 10 — Knowledge features"

echo "Installing stacked pull request support (best effort)"
if ! gh extension list | grep -q 'github/gh-stack'; then
  gh extension install github/gh-stack || echo "Warning: install gh-stack manually if stacked PRs are needed."
fi

if [[ "$WIKI_ENABLED" == "1" ]]; then
  echo "Publishing SEO-friendly wiki pages"
  wiki_dir="$(mktemp -d)"
  cleanup() { rm -rf "$wiki_dir"; }
  trap cleanup EXIT
  if ! git clone "https://github.com/$REPO.wiki.git" "$wiki_dir" >/dev/null 2>&1; then
    git -C "$wiki_dir" init -b master >/dev/null
    git -C "$wiki_dir" remote add origin "https://github.com/$REPO.wiki.git"
  fi
  mkdir -p "$wiki_dir/assets"
  cat > "$wiki_dir/assets/architecture-overview.svg" <<'SVG'
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="500" role="img" aria-labelledby="title desc"><title id="title">Rellune architecture overview placeholder</title><desc id="desc">Placeholder for provider adapters, canonical SQLite storage, and rebuildable FTS5 search.</desc></svg>
SVG
  cat > "$wiki_dir/assets/canonical-model.svg" <<'SVG'
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="700" role="img" aria-labelledby="title desc"><title id="title">Rellune canonical model placeholder</title><desc id="desc">Placeholder for conversations, messages, provenance, projects, and tags.</desc></svg>
SVG
  cat > "$wiki_dir/assets/project-workflow.svg" <<'SVG'
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="500" role="img" aria-labelledby="title desc"><title id="title">Rellune Project Kanban placeholder</title><desc id="desc">Placeholder for a screenshot of the RellunePrj GitHub Project workflow.</desc></svg>
SVG
  cat > "$wiki_dir/assets/import-search-flow.svg" <<'SVG'
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="500" role="img" aria-labelledby="title desc"><title id="title">Rellune import and search flow placeholder</title><desc id="desc">Placeholder for import, normalize, search, browse, export, and backup.</desc></svg>
SVG
  cat > "$wiki_dir/Home.md" <<'WIKI'
# Rellune — Local-First AI Conversation Archive

Rellune is a privacy-aware, provider-independent archive for ChatGPT and Grok
conversation exports. It provides local SQLite persistence, FTS5 search,
projects, tags, deterministic export, backup/restore, migrations, and opt-in
managed retention.

## Start here

- [[Getting Started]]
- [[Architecture and Data Model]]
- [[Development and Contribution]]
- [[Release and Versioning]]
- [[Privacy and Data Retention]]
- [[Roadmap and Project Board]]

Rellune is local-first: the canonical archive stays on the user's machine and
derived search/export data can be rebuilt.

![Local-first Rellune architecture from provider adapters to SQLite and FTS5](assets/architecture-overview.svg)
*Figure: Replace this placeholder with a final architecture diagram.*
WIKI
  cat > "$wiki_dir/Getting-Started.md" <<'WIKI'
# Getting Started

## Requirements

Python 3.11+ and SQLite with FTS5 support.

```bash
git clone https://github.com/totalbrain/rellune.git
cd rellune
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m unittest discover -s tests -v
```

## First local archive

```bash
rellune --database archive.sqlite3 import chatgpt export.json
rellune --database archive.sqlite3 search "keyword"
rellune --database archive.sqlite3 browse CONVERSATION_ID
rellune --database archive.sqlite3 export export.json
rellune --database archive.sqlite3 backup archive.backup.sqlite3
```

Never commit personal exports, tokens, or secrets.

![Rellune import, normalize, search, browse, export, and backup flow](assets/import-search-flow.svg)
*Figure: Replace this placeholder with a CLI or UI flow illustration.*
WIKI
  cat > "$wiki_dir/Architecture-and-Data-Model.md" <<'WIKI'
# Architecture and Data Model

Provider adapters normalize into a canonical model. SQLite is authoritative;
FTS5, previews, and exports are derived and rebuildable. Application services
own import, search, browse, organization, export, deletion, backup, restore,
and retention boundaries.

See the repository's architecture documents and ADRs for the durable contract.

![Rellune canonical conversation, message, provenance, project, and tag model](assets/canonical-model.svg)
*Figure: Replace this placeholder with a canonical data model diagram.*
WIKI
  cat > "$wiki_dir/Development-and-Contribution.md" <<'WIKI'
# Development and Contribution

Use `develop` for integration, `alpha` for unstable previews, `beta` for
feature-frozen release candidates, and `main` for stable releases. Work in a
short-lived `feature/`, `fix/`, `docs/`, `test/`, or `chore/` branch and open a
pull request.

Run `python -m unittest discover -s tests -v` and keep real exports out of git.
Read `CONTRIBUTING.md`, `docs/DEVELOPMENT-LIFECYCLE.md`, and the Project board.

![Rellune Project workflow from backlog through release](assets/project-workflow.svg)
*Figure: Replace this placeholder with a Project Kanban screenshot.*
WIKI
  cat > "$wiki_dir/Release-and-Versioning.md" <<'WIKI'
# Release and Versioning

Rellune uses Semantic Versioning. Tags use `vMAJOR.MINOR.PATCH`; pre-releases
use `-alpha.N` and `-beta.N`. A release requires passing CI, changelog notes,
documentation, migration/privacy review, and a tested backup/restore path.
WIKI
  cat > "$wiki_dir/Privacy-and-Data-Retention.md" <<'WIKI'
# Privacy and Data Retention

The default importer does not retain raw input. Opt-in retention uses a managed
directory, opaque SHA-256 names, size limits, path validation, and purge APIs.
Logs and issues must not contain message bodies, raw provider payloads, tokens,
or personal export data.
WIKI
  cat > "$wiki_dir/Roadmap-and-Project-Board.md" <<WIKI
# Roadmap and Project Board

The project is **$PROJECT_TITLE**. It uses table, Kanban, and roadmap views with
Status, Priority, Stage, Area, Target, and Size fields.

- Stage 7.1: release hardening and benchmark thresholds.
- Stage 8: local API, minimal UI, multi-archive support, and backup UX.
- Stage 9: provider contract tests, capability matrix, Claude, Gemini, and more.
- Stage 10: traceable knowledge extraction, semantic search, graph projections,
  and context packaging.

See the GitHub issues and milestones for executable work items.
WIKI
  git -C "$wiki_dir" config user.name "Rellune Automation"
  git -C "$wiki_dir" config user.email "actions@users.noreply.github.com"
  git -C "$wiki_dir" add .
  git -C "$wiki_dir" commit -m "Build Rellune contributor wiki" >/dev/null 2>&1 || true
  git -C "$wiki_dir" push origin HEAD >/dev/null
fi

echo "Done. Project: https://github.com/$OWNER?tab=projects"
echo "Repository: https://github.com/$REPO"
echo "Next: protect main/develop/alpha/beta and review the Project views."
