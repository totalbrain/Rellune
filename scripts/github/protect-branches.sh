#!/usr/bin/env bash
set -Eeuo pipefail

# Apply branch protection after the matching CI workflows and branch contents
# have been synchronized. This script deliberately does not require an
# approving review: the current project has one primary maintainer, and a
# self-review requirement would block that maintainer from merging PRs.
#
# Usage:
#   gh auth login
#   ./scripts/github/protect-branches.sh
#
# Optional:
#   REPO=owner/name
#   REQUIRE_APPROVALS=1   (enable after an independent maintainer is available)
#   ENFORCE_ADMINS=true   (default true)

REPO="${REPO:-totalbrain/rellune}"
REQUIRE_APPROVALS="${REQUIRE_APPROVALS:-0}"
ENFORCE_ADMINS="${ENFORCE_ADMINS:-true}"

need() { command -v "$1" >/dev/null 2>&1 || { echo "Missing command: $1" >&2; exit 1; }; }
need gh
need jq
gh auth status >/dev/null

protect_branch() {
  local branch="$1"
  local checks_json="$2"
  local reviews_json

  if [[ "$REQUIRE_APPROVALS" == "1" ]]; then
    reviews_json='{"dismiss_stale_reviews":true,"require_code_owner_reviews":false,"required_approving_review_count":1}'
  else
    reviews_json='{"dismiss_stale_reviews":true,"require_code_owner_reviews":false,"required_approving_review_count":0}'
  fi

  echo "Protecting $REPO:$branch"
  jq -n \
    --argjson checks "$checks_json" \
    --argjson reviews "$reviews_json" \
    --argjson enforce "$ENFORCE_ADMINS" \
    '{
      required_status_checks: {strict:true, contexts:$checks},
      enforce_admins:$enforce,
      required_pull_request_reviews:$reviews,
      restrictions:null,
      required_linear_history:true,
      allow_force_pushes:false,
      allow_deletions:false,
      required_conversation_resolution:true
    }' |
    gh api --method PUT "repos/$REPO/branches/$branch/protection" --input - >/dev/null
}

PRODUCT_CHECKS='["Python 3.11","Python 3.12","Python 3.13"]'
DOCS_CHECKS='["Documentation"]'

# Product source and test branches.
protect_branch develop "$PRODUCT_CHECKS"
protect_branch alpha "$PRODUCT_CHECKS"

# Documentation-only branches before the MVP Beta product promotion.
protect_branch beta "$DOCS_CHECKS"
protect_branch main "$DOCS_CHECKS"

echo "Branch protection applied. Verify required check names and branch settings in GitHub."
