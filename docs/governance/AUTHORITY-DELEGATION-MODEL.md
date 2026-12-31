---
document_id: RELLUNE-GOV-002
title: "Rellune — Authority Delegation and Appointment Model"
document_type: governance-policy
status: active
version: "1.0"
created: 2026-12-20
last_updated: 2026-12-20
language: en
accountable_role: Project Owner / Governance Authority
accountable_identity: TBD
related_documents:
  - ROLES-RESPONSIBILITIES-AND-AUTHORITY.md
  - CODE-OWNER-POLICY.md
  - RELEASE-AUTHORIZATION-POLICY.md
---

# Rellune — Authority Delegation and Appointment Model

**Status:** Active normative policy

## 1. Purpose

This policy defines how project authority is appointed, delegated, constrained, recorded, reviewed, suspended, and revoked. A role title without a valid appointment or delegation record does not grant the powers described for that role.

## 2. Governing principles

1. The Project Owner is the accountable Project Governance Authority.
2. Delegation must be explicit, written, scoped, and recorded before the delegated power is exercised.
3. Authority is limited by role, operation, repository, branch, path, environment, and time where applicable.
4. No delegate may sub-delegate unless the delegation record expressly permits it.
5. A delegation cannot grant powers the delegator does not hold.
6. Repository permissions are technical capabilities, not proof of policy authorization.
7. A technical permission must not be used beyond the corresponding policy delegation.
8. The least-privilege principle applies to human and automation identities.

## 3. Appointment and removal

### 3.1 Project Owner

The Project Owner is the default accountable role. The identity is currently `TBD` and must be recorded in the authority register. Until an identity is recorded, no other person may infer Project Owner powers from being the Primary Developer, repository administrator, or Maintainer.

### 3.2 Maintainers

The Project Owner appoints and removes Maintainers. Each appointment must record:
- person or automation identity;
- role and appointment date;
- repository and operational scope;
- permitted powers and prohibited operations;
- branch/path/environment restrictions;
- whether CI exception or promotion authority is delegated;
- whether remote repository administration is permitted;
- start date, expiry/review date, and revocation conditions.

Maintainer appointments are individual and non-transferable.

### 3.3 Code Owners

Code Owner assignments must be path-based where practical and recorded in the canonical `CODEOWNERS` file and ownership register. A Code Owner assignment grants review responsibility for the designated scope, not general repository administration or governance authority.

### 3.4 Release Authority and Release Executors

The Project Owner appoints Release Authority and Release Executors. The appointment must state the permitted release channels, repositories, environments, operations, and any role-separation safeguards. A Release Executor must not approve the release they execute unless an explicit governance exception permits the overlap and compensating controls are recorded.

## 4. Delegation record

Every delegation must contain:

| Field | Required content |
|---|---|
| Delegation ID | Unique stable identifier |
| Delegator | Identity and authority basis |
| Delegate | Human or automation identity |
| Role | Maintainer, Release Authority, Release Executor, or other defined role |
| Scope | Repository, branches, paths, environments, and operation types |
| Powers | Explicit allowed decisions/actions |
| Exclusions | Explicit prohibited actions |
| Limits | Monetary, risk, time, frequency, or other limits where relevant |
| Effective period | Start and expiry/review date |
| Sub-delegation | Allowed or prohibited |
| Evidence | Approval record and relevant links |
| Status | Active, suspended, expired, or revoked |

No blank or implied scope may be interpreted as unrestricted authority.

## 5. Maintainer power catalogue

A Maintainer may exercise only powers checked and described in their individual delegation record.

Possible delegated powers include:
- issue triage and routine maintenance coordination;
- task/target-branch clarification within existing branch policy;
- assignment of reviewers and coordination of contribution workflow;
- administration of specified repository settings;
- approval of specified branch-promotion records;
- authorization of a defined CI exception;
- execution of specifically listed remote operations.

The following are never implied by Maintainer status:
- amendment of project-wide governance;
- appointment or removal of other Maintainers;
- unrestricted permission changes;
- bypass of mandatory reviews or non-waivable controls;
- Release Authority;
- unrestricted force-push, remote deletion, or release publication.

## 6. CI exception authority

A CI exception is valid only when all of the following are true:
1. The specific check, commit, branch, and affected change are identified.
2. The delegation record explicitly grants the authorizer CI exception authority.
3. The reason the check cannot pass or cannot run is documented.
4. Risk, impact, and compensating controls are documented.
5. The exception has a narrow scope and expiry/closure condition.
6. The Code Owner records the technical risk assessment.
7. The decision is recorded by the authorized Maintainer or Project Owner.
8. Release Authority separately determines whether the exception is acceptable for release, if release is involved.

A Code Owner's risk assessment is not CI exception authorization.

The following obligations are non-waivable through routine CI exceptions:
- unresolved critical security vulnerabilities;
- unresolved critical privacy or personal-data exposure;
- legal/compliance obligations;
- known data-integrity or unrecoverable data-loss defects;
- required authorization and provenance for a release;
- mandatory repository permission and access-control safeguards.

An exception cannot silently convert a failed or skipped check into a passing result. Reports must state the exception accurately.

## 7. Suspension, expiry, and revocation

The Project Owner may suspend or revoke a delegation at any time. A delegation automatically expires at its recorded expiry date unless renewed. On suspension/revocation:
- remove or reduce corresponding technical permissions promptly;
- invalidate outstanding tokens or credentials where applicable;
- review pending operations and approvals;
- update the authority register;
- retain the decision record for audit.

A delegate must stop exercising authority when they know it has expired, been suspended, or been revoked.

## 8. Authority register

Maintain a controlled register containing current and historical appointments, delegations, Code Owner path assignments, Release Authority appointments, Release Executor identities, and revocations.

The register must not contain credentials or secrets. It should include links to approval evidence and the date of the last review.

## 9. Conflicts and escalation

A person must disclose a material conflict of interest and recuse themselves from the affected decision where impartiality may be compromised. Escalate unresolved authority disputes to the Project Owner. If the Project Owner identity is not yet recorded or is unavailable, stop the affected governance-sensitive operation; do not infer a substitute authority.

## 10. Review hint

`↺` Review delegation duration and revalidation cadence after the project has an established maintainer team. The current requirements remain effective until formally amended.
