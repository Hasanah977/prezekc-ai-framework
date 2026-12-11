# Product & Behavior Specification (`spec.md` — Spec-Fast Mode)

> Prezekc Working Model v0.6.0 | WHAT & WHY (Testable Specification Without Premature Tech Details)

Focus strictly on **WHAT** the product must do and **WHY** users need it. Defer languages, frameworks, and database schemas to `plan.md` unless fixed as an explicit external constraint.

## Document Control

| Field | Value |
|---|---|
| Project | [Project Name] |
| Version | 0.1 |
| Status | `DRAFT` \| `CLARIFYING` \| `IN_REVIEW` \| `APPROVED` |
| Owner | [Project Owner] |
| Clarify Gate | `PENDING` \| `COMPLETED` |
| Approved By | [Owner or Pending] |

## 1. Problem, Goal & Success KPI

- **Problem Statement:** [What real user or organizational problem are we solving?]
- **Target Users / Roles:** [Who uses the system and what are their primary jobs-to-be-done?]
- **Success KPI:** [How will we know the system succeeded and users enjoy using it?]

## 2. Scope & Exclusions

- **In Scope:** [Core capabilities for this release]
- **Out of Scope:** [Explicitly excluded items to prevent scope creep]
- **Personal Data (PII) Involved?** `NO` | `YES` *(If `YES`, activate `skills/pdp-compliance-and-audit/SKILL.md`)*

## 3. Core User Flows & Testable Requirements

| ID | Actor | Requirement (Observable Behavior) | Acceptance Criteria (Given / When / Then) | Priority |
|---|---|---|---|---|
| `SPEC-001` | [Role] | [System shall ...] | Given ..., when ..., then ... | `MUST` |
| `SPEC-002` | [Role] | [System shall ...] | Given ..., when ..., then ... | `SHOULD` |

## 4. Non-Functional & UX Expectations

- **Usability / User Delight:** Primary daily actions reachable in 1–3 clicks; form inputs preserved on error; clear empty states and human microcopy.
- **Security & Privacy:** Role-based access, validation, and data protection proportional to data sensitivity.
- **Performance & Reliability:** [Concrete constraints or `UNKNOWN — confirm in Clarify`]

## 5. Clarify Gate Log (Ambiguity Resolution)

> **Mandatory before `plan.md`:** AI lists every ambiguous or missing detail below, asks the owner, and updates Sections 1–4 before designing the solution.

| Question ID | Ambiguity / Gap | Owner Answer | Spec Updated? |
|---|---|---|---|
| `CLQ-001` | [e.g., What happens when a user submits duplicate records?] | [Pending / Answer] | `NO` \| `YES` |
