# Rellune Role Guidelines — Document Package

This package defines complementary role-specific operating rules and their relationship to the project's normative governance documents.

## Documents

- `ROLES-RESPONSIBILITIES-AND-AUTHORITY.md` — normative role definitions, authority domains, branch purpose, and separation of duties.
- `AUTHORITY-DELEGATION-MODEL.md` — appointments, delegation, limits, CI exceptions, revocation, and authority records.
- `RELEASE-AUTHORIZATION-POLICY.md` — normative release eligibility, approval, execution, publication, and withdrawal.
- `DEVELOPER-GUIDELINES.md` — Primary Developer workflow, local-first development, Git operations, and Codex efficiency.
- `CONTRIBUTOR-GUIDELINES.md` — contributor expectations, branch rules, Pull Requests, quality, and security.
- `CODE-OWNER-POLICY.md` — ownership, review, high-risk independence, and enforcement verification.

## Integration guidance

1. Keep the repository-root `AGENTS.md` as the operational instruction entry point for AI coding agents.
2. Add concise references from `AGENTS.md` to the applicable policies; do not duplicate full policy text.
3. Store the governance documents in the repository's canonical governance documentation location after inventorying the existing tree.
4. Reconcile equivalent existing policies rather than blindly overwriting them.
5. Treat GitHub `CODEOWNERS`, branch protection/rulesets, required checks, and repository permissions as separate enforcement mechanisms.
6. Verify live settings independently. Documentation does not activate enforcement.
7. Keep checklists subordinate to normative policies. A checklist records evidence; it does not grant authority or waive a policy gate.
8. Validate links, branch names, paths, CI requirements, and role assignments against the live repository before merging.

## Authority and precedence

The Roles and Authority Model, Authority Delegation Model, and Release Authorization Policy are normative. Role guidelines operationalize those policies. `AGENTS.md` supplies instructions for AI coding agents and cannot grant human governance authority or override repository-enforced controls. Tool READMEs describe actual tool behavior and cannot authorize operations.

## Repository state

These documents define policy; they do not themselves change GitHub permissions, branch protection, `CODEOWNERS` enforcement, CI configuration, repository state, or release permissions. Any such change requires the authority and execution approvals defined by the governance policies.
