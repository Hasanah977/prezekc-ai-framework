# Controlled Change Request

> PREZEKC AI v0.4.0 | Baseline Change Control (`CHG-*`)

Use this template whenever a requested change modifies an approved PRD, SRS, SDD, public API, data contract, or product scope.

## Change Metadata

| Field | Value |
|---|---|
| Change ID | `CHG-001` |
| Title | [Short descriptive title] |
| Requested By | [Stakeholder / Owner / Developer] |
| Date | [YYYY-MM-DD] |
| Type | `SCOPE_CHANGE` \| `REQUIREMENT_UPDATE` \| `ARCHITECTURE_CHANGE` \| `DEFECT_FIX` |
| Status | `DRAFT` \| `IN_REVIEW` \| `APPROVED` \| `REJECTED` \| `IMPLEMENTED` |
| Approved By | [Project Owner or `Pending`] |

## 1. Change Description and Reason

- **Current Behavior / Baseline:** [What is currently specified or implemented.]
- **Proposed Change:** [Exact modification requested.]
- **Justification / Evidence:** [Why this change is needed; reference bug report, user feedback, or constraint.]

## 2. Impact Analysis

| Artifact / Area | Affected? | Impacted IDs / Files | Required Update |
|---|---|---|---|
| PRD | `YES` \| `NO` | [e.g., `PRD-FR-002`] | [Description or `None`] |
| SRS & RTM | `YES` \| `NO` | [e.g., `SRS-FR-002.1`] | [Description or `None`] |
| SDD & Flowchart | `YES` \| `NO` | [e.g., `DES-003`, `ADR-002`] | [Description or `None`] |
| Database / API Contracts | `YES` \| `NO` | [e.g., `API-004`] | [Description or `None`] |
| Implementation & Tests | `YES` \| `NO` | [Files / `TC-*`] | [Description or `None`] |

## 3. Risks and Rollback Plan

- **Risks:** [Regression, migration, or compatibility risks.]
- **Rollback Strategy:** [How to revert safely if verification fails.]

## 4. Verification Requirements

- [ ] Affected baselines updated without renumbering approved IDs.
- [ ] Implementation matches approved change scope.
- [ ] Targeted and regression tests executed and recorded in `verification-log.md`.

## 5. Owner Decision

- **Decision:** `PENDING` | `APPROVED` | `CHANGES_REQUESTED` | `REJECTED`
- **Notes:** [Owner comments and conditions]
