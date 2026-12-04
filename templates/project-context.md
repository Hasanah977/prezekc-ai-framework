# Project Context

> PREZEKC AI v0.4.0 | Durable Session Continuity Record

## Document Control

| Field | Value |
|---|---|
| Project | [Project Name] |
| Profile | `SOFTWARE_DEVELOPMENT` \| `SYSTEM_ANALYSIS` \| `ACADEMIC_RESEARCH` \| `DOCUMENTATION` \| `MAINTENANCE` |
| Active Phase | `P01` – `P09` |
| Owner | [Project Owner] |
| Last Updated | [YYYY-MM-DD] |

## 1. Objective and Scope

- **Primary Goal:** [One-to-two sentence statement of what this project delivers.]
- **Target Platforms:** [Web / Android / iOS / CLI / API]
- **In Scope:** [Brief summary of approved scope.]
- **Out of Scope:** [Explicit exclusions.]

## 2. Active Baselines

| Artifact | Path | Version | Approval Status |
|---|---|---|---|
| PRD | `[path/to/prd.md]` | [Version or N/A] | `DRAFT` \| `IN_REVIEW` \| `APPROVED` \| `N/A` |
| SRS | `[path/to/srs.md]` | [Version or N/A] | `DRAFT` \| `IN_REVIEW` \| `APPROVED` \| `N/A` |
| RTM | `[path/to/rtm.md]` | [Version or N/A] | `DRAFT` \| `IN_REVIEW` \| `APPROVED` \| `N/A` |
| SDD | `[path/to/system-design.md]` | [Version or N/A] | `DRAFT` \| `IN_REVIEW` \| `APPROVED` \| `N/A` |
| UI/UX Flow | `[path/to/ui-ux-flow.md]` | [Version or N/A] | `DRAFT` \| `IN_REVIEW` \| `APPROVED` \| `N/A` |

## 3. Approved Technology Stack

> Detailed rationale and alternatives are maintained in the SDD and `decisions.md`.

| Layer | Technology | Version | Decision Ref |
|---|---|---|---|
| Language / Runtime | [e.g., Python / TypeScript] | [Version] | `ADR-001` |
| Framework | [e.g., FastAPI / Next.js] | [Version] | `ADR-002` |
| Database / Storage | [e.g., PostgreSQL / SQLite] | [Version] | `ADR-003` |
| Testing / Tooling | [e.g., pytest / vitest] | [Version] | `ADR-004` |

## 4. Current State and Active Work

- **Current Milestone / Task:** [Link or ID from `tasks.md`]
- **Last Verified State:** [Summary from `verification-log.md`]
- **Open Decisions / Blockers:** [List unresolved questions requiring owner input or `None`.]

## 5. Continuity Notes

- Read this file and run `python .prezekc/framework/tools/prezekc.py status --project .` at session start before inspecting the entire repository.
- Update this record whenever an approved baseline, active phase, or major technical decision changes.
