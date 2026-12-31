#!/usr/bin/env bash
set -Eeuo pipefail

# Apply the Rellune branch protection policy after gh auth login.
# Review the required check names if the CI workflow job names change.

REPO="${REPO:-totalbrain/rellune}"
need() { command -v "$1" >/dev/null 2>&1 || { echo "Missing command: $1" >&2; exit 1; }; }
need gh
need jq
gh auth status >/dev/null

for branch in main develop alpha beta; do
  echo "Protecting $REPO:$branch"
  jq -n \
    '{required_status_checks:{strict:true,contexts:["Python 3.11","Python 3.12","Python 3.13"]},
      enforce_admins:true,
      required_pull_request_reviews:{dismiss_stale_reviews:true,require_code_owner_reviews:true,required_approving_review_count:1},
      restrictions:null,
      required_linear_history:true,
      allow_force_pushes:false,
      allow_deletions:false,
      required_conversation_resolution:true}' |
    gh api --method PUT "repos/$REPO/branches/$branch/protection" --input - >/dev/null
done

echo "Branch protection applied. Verify required checks in repository settings."
