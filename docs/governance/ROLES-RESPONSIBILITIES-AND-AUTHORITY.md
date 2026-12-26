---
document_id: RELLUNE-GOV-001
title: "Rellune — Roles, Responsibilities & Authority Model"
document_type: project-governance
status: active
version: "1.0"
created: 2026-12-20
last_updated: 2026-12-20
language: en
scope:
  - project-governance
  - development
  - contribution
  - code-ownership
  - release-authority
  - repository-operations
audience:
  - project-owner
  - maintainers
  - developers
  - contributors
  - code-owners
  - release-authority
  - ai-coding-agents
accountable_role: Project Owner / Governance Authority
accountable_identity: TBD
tags:
  - governance
  - roles-and-responsibilities
  - authority-model
  - delegation
  - separation-of-duties
related_documents:
  - AUTHORITY-DELEGATION-MODEL.md
  - RELEASE-AUTHORIZATION-POLICY.md
  - DEVELOPER-GUIDELINES.md
  - CONTRIBUTOR-GUIDELINES.md
  - CODE-OWNER-POLICY.md
  - AGENTS.md
planned_dependencies:
  - AUTHORITY-DELEGATION-MODEL.md
  - RELEASE-AUTHORIZATION-POLICY.md
  - checklists/DEVELOPER-CHECKLIST.md
  - checklists/CONTRIBUTOR-CHECKLIST.md
  - checklists/CODE-OWNER-CHECKLIST.md
  - checklists/RELEASE-AUTHORIZATION-CHECKLIST.md
---

# Rellune — Roles, Responsibilities & Authority Model

**Status:** Active normative policy  
**Precedence:** This document defines project roles and authority domains. The delegation and release policies define their respective operational details. Role-specific guidelines and checklists must conform to this model.

## 1. Purpose

This document establishes the roles, responsibilities, decision rights, and authority boundaries governing Rellune. It applies to human project participants and AI coding agents.

The policy separates implementation, review, governance, repository administration, and release authorization. A role title grants only the powers expressly defined for that role or explicitly delegated under `AUTHORITY-DELEGATION-MODEL.md`.

## 2. Normative language and review hint

The terms **MUST**, **MUST NOT**, **REQUIRED**, **SHOULD**, and **MAY** are normative.

The marker `↺` identifies a defined rule or configuration value that may merit future review. It does not make the rule optional, pending, or inactive.

## 3. Roles

### 3.1 Project Owner

The Project Owner is the accountable human role for the project as a whole and is the default holder of Project Governance Authority.

The Project Owner:
- owns the project-wide governance model and resolves policy conflicts;
- appoints and removes Maintainers and delegates authority in writing;
- appoints or designates Release Authority and Release Executors;
- approves project-wide architecture, policy, branch-purpose, and release-governance changes;
- resolves escalated disputes that cannot be resolved within delegated authority;
- ensures that required authority and enforcement records are maintained.

The Project Owner may delegate defined decisions and execution powers but remains accountable for the governance framework. Delegation does not transfer unrestricted Project Owner authority.

**Identity:** TBD. The role and its powers are effective; the identity must be recorded in the authority register when assigned.

### 3.2 Project Governance Authority

Project Governance Authority is the authority domain exercised by the Project Owner or by a person holding a specific written delegation.

It covers:
- project-wide technical direction and architecture principles;
- normative governance and development policies;
- branch-purpose rules and promotion policy;
- role appointments, authority delegation, and ownership assignments;
- repository-wide security, privacy, and contribution requirements;
- resolution of conflicts between normative project documents.

No person acquires this authority merely by being a Primary Developer, Developer, Contributor, Code Owner, or Maintainer.

### 3.3 Maintainer

A Maintainer is a person appointed by the Project Owner and recorded in the authority register. A Maintainer exercises only the powers expressly delegated to them.

Within the recorded scope, a Maintainer MAY:
- coordinate routine maintenance and triage;
- clarify task scope and target branches under the existing branch policy;
- assign routine issues and coordinate reviews;
- administer specifically delegated repository settings;
- approve promotion records when promotion authority is explicitly delegated;
- authorize a narrowly scoped CI exception only when the delegation record expressly grants that power and the exception satisfies the non-waivable controls in the release/governance policies;
- perform or authorize remote repository operations only within the recorded permission and operation scope.

A Maintainer MUST NOT, solely by virtue of the title:
- amend project-wide governance or architecture policy;
- appoint another Maintainer or delegate their own authority;
- bypass branch protection, required reviews, or non-waivable security controls;
- grant themselves Release Authority;
- authorize or publish a release unless separately appointed/delegated;
- infer permission to force-push, delete remote refs, or change repository administration.

Appointment, scope, expiry, suspension, removal, and delegation are governed by `AUTHORITY-DELEGATION-MODEL.md`.

### 3.4 Primary Developer

The Primary Developer is a Developer assigned responsibility for day-to-day implementation coordination, local development workflows, and preparation of changes for review.

The Primary Developer MAY:
- coordinate implementation tasks and local development environments;
- create and manage task branches/worktrees within the local repository;
- implement features, fixes, tests, and technical documentation;
- perform permitted local commits and safe local merges/rebases;
- prepare pull requests and promotion/release evidence;
- recommend architecture or policy changes for governance review.

The designation does not automatically grant Code Owner, Maintainer, Governance, repository-administration, remote-merge, or Release Authority.

### 3.5 Developer

A Developer implements and maintains project code, tests, tooling, and technical documentation. Developers operate within the assigned task scope and the applicable branch, privacy, and security policies.

Implementation authority does not imply review, governance, repository-administration, or release authority.

### 3.6 Contributor

A Contributor submits code, tests, documentation, or other improvements under the contribution process. Contribution does not grant merge, governance, repository-administration, or release authority.

### 3.7 Code Owner

A Code Owner is assigned responsibility for reviewing changes to designated paths or components.

A Code Owner:
- evaluates correctness, architecture, maintainability, security, privacy, compatibility, and operational impact;
- approves or requests changes within the assigned ownership scope;
- identifies cross-cutting risks and requests additional review;
- records material review rationale and any accepted limitations.

Code Owner approval is review authority only. It is not, by itself, governance authority, permission to bypass repository controls, promotion authority, or Release Authority.

### 3.8 Release Authority

Release Authority is the decision-making authority that approves or rejects publication of a specific release candidate.

It is held by the Project Owner unless explicitly delegated to a named person for a defined release scope. A Release Authority decision must identify the exact source branch and commit SHA, release channel, version, evidence, and any valid exception.

Release Authority is distinct from release preparation and publication execution. A Code Owner or Maintainer does not acquire Release Authority automatically.

**Identity/delegation:** TBD; the role and decision requirements are effective.

### 3.9 Release Executor

A Release Executor is a human or automation identity permitted to perform the publication steps after a valid release authorization.

The Release Executor:
- verifies that the authorization matches the exact artifact, version, source commit, and target;
- performs only the authorized publication operations;
- records execution evidence and the resulting references;
- stops if the artifact or target differs from the authorization.

Execution permission is not permission to approve a release or change its authorized contents.

**Identity:** TBD; assignment must be recorded before publication.

### 3.10 AI Coding Agent

An AI coding agent is an implementation assistant operating under `AGENTS.md`, task instructions, and the authority model.

An agent MAY inspect, analyze, edit, test, and prepare local changes within the granted task scope. It MUST NOT:
- appoint people or delegate human authority;
- treat its own output as independent human review;
- change governance policy without the Project Owner's explicit task authorization;
- bypass repository permissions, branch protection, required checks, or review requirements;
- infer authorization for remote writes, destructive operations, or release publication from a general request to work on the project.

## 4. Authority domains

| Authority domain | Meaning | Normal holder |
|---|---|---|
| Implementation | Create or modify code, tests, tooling, and documentation | Developer / Primary Developer |
| Review | Evaluate and approve changes within assigned paths | Code Owner / authorized reviewer |
| Governance | Define project-wide rules and technical direction | Project Owner; specifically delegated authority |
| Maintenance | Exercise delegated routine maintenance powers | Appointed Maintainer |
| Repository administration | Change GitHub permissions, rulesets, branch protections, and settings | Explicitly authorized administrator |
| Promotion | Approve controlled transfer between purpose-specific branches | Project Owner or explicitly delegated Maintainer |
| Release authorization | Approve a specific release | Release Authority |
| Release execution | Publish the specifically authorized release | Release Executor |

Holding one domain does not automatically confer another.

## 5. Branch-purpose policy

The following branch boundaries are normative:

- `develop`: complete, continuously evolving project reference, including product code, tests, fixtures, documentation, and development tools.
- `alpha`: Alpha candidate code and validation.
- `beta`: documentation and explicitly permitted repository configuration only; no product code.
- `main`: official documentation and project information only; no product code.

These are purpose-specific snapshots, not automatically synchronized branches. No branch is a permanent mirror of another. Changes are transferred only through controlled promotion.

Release channels (for example, alpha, beta, stable) are release classifications, not Git branch names. A release channel MUST NOT be inferred from a similarly named branch. Every release authorization must state and validate its exact source branch and commit SHA. `↺` Review the channel-to-source eligibility matrix when the release policy is expanded; until then, no implicit mapping exists.

## 6. Separation of duties

- Local implementation does not grant remote publication permission.
- Local merge/rebase does not authorize pushing or merging a remote Pull Request.
- Code Owner approval does not authorize promotion or release publication.
- Maintainer status does not imply unrestricted governance or repository-administration powers.
- Release preparation does not imply release authorization.
- Release execution does not imply authority to alter the approved artifact.
- One person may hold multiple roles only when each appointment/delegation is separately recorded and applicable independence safeguards are observed.

For high-risk changes, independent qualified review is REQUIRED where available. If unavailable, the limitation, compensating controls, and proceed/hold decision must be recorded. Automated checks do not substitute for independent human review where human review is required.

## 7. Policy precedence and enforcement

The normative hierarchy is:
1. This Roles and Authority Model.
2. `AUTHORITY-DELEGATION-MODEL.md` for appointments and delegated powers.
3. `RELEASE-AUTHORIZATION-POLICY.md` for release eligibility and publication.
4. Role-specific policies and guidelines.
5. `AGENTS.md` as operational instructions for AI coding agents.
6. Checklists as evidence aids.
7. Tool README/help as descriptions of actual tool behavior.

Actual GitHub enforcement is provided by repository permissions, `CODEOWNERS`, branch protection/rulesets, required checks, and release permissions—not by Markdown alone.

A verification register must record each intended control, actual setting, scope, evidence, verifier, date, discrepancy, and remediation. No document may claim a control is active without live verification.

## 8. Maintenance

Changes to roles, authority domains, branch purpose, delegation, or release decision rights are governance changes. They must be approved by the Project Owner and reconciled across dependent documents and repository controls.
