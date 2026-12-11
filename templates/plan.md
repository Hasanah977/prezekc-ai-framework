# Technical Plan (`plan.md` — Spec-Fast Mode)

> Prezekc Working Model v0.6.0 | HOW to Build It (Stack Rationale, Flowchart, Data & Risk Summary)

Complete and obtain owner approval for this plan **before** writing production code.

## Document Control

| Field | Value |
|---|---|
| Project | [Project Name] |
| Source Spec | `spec.md` v[Version] (`APPROVED`) |
| Version | 0.1 |
| Status | `DRAFT` \| `IN_REVIEW` \| `APPROVED` |
| Pre-Code Analyze Gate | `PENDING` \| `PASS` \| `CHANGES_REQUESTED` |
| Approved By | [Owner or Pending] |

## 1. Technology Stack & Justification

| Layer | Selected Technology | Version | Alternatives Considered | Rationale | ADR Ref |
|---|---|---|---|---|---|
| Language / Runtime | [e.g., TypeScript / Python] | [Version] | [Options] | [Why it fits spec & team] | `ADR-001` |
| Framework | [e.g., Next.js / FastAPI] | [Version] | [Options] | [Why it fits scope & UX] | `ADR-002` |
| Database / Storage | [e.g., PostgreSQL / SQLite] | [Version] | [Options] | [Why it fits data & scale] | `ADR-003` |
| Testing & Tooling | [e.g., Vitest / pytest] | [Version] | [Options] | [Verification capability] | `ADR-004` |

## 2. Core System Flowchart (Pre-Coding)

```mermaid
flowchart TD
    A([Start]) --> B[User Input / Request]
    B --> C{Validate Input}
    C -- Invalid --> D[Preserve Input & Show Human Error]
    D --> B
    C -- Valid --> E[Execute Core Logic]
    E --> F[(Persist Data / Audit Log)]
    F --> G[Reactive UI Update / Response]
    G --> H([End])
```

## 3. Architecture, Data & Interface Sketch

- **Module Boundaries:** [Main folders/modules and their responsibilities]
- **Key Entities / Tables:** [Core tables/collections; include `audit_logs` & `user_consents` if PII is handled]
- **Critical APIs / Screens:** [Key routes/views and interaction states (`loading`, `empty`, `error`, `success`)]

## 4. Key Risks & Mitigations

> Link to `risk-register.md` for medium/high-risk projects.

| Risk ID | Risk | Impact | Mitigation |
|---|---|---|---|
| `RSK-001` | [Top technical, security, or adoption risk] | `LOW` \| `MEDIUM` \| `HIGH` | [Concrete prevention or fallback] |

## 5. Pre-Code Analyze Gate (Fresh-Eyes Cross-Artifact Check)

> Run a stateless read-only **Fresh-Eyes Review** comparing `constitution.md`, `spec.md`, `plan.md`, and `tasks.md` before coding.

- [ ] Every `MUST` requirement in `spec.md` is covered in `plan.md` and mapped to at least one task in `tasks.md`.
- [ ] No unapproved scope or speculative dependency exists in `plan.md` or `tasks.md`.
- [ ] All `Clarify` questions (`CLQ-*`) are resolved and reflected in `spec.md`.
- [ ] If PII is present, PDP encryption (`AES-256-GCM` + Blind Index), `audit_logs`, and `user_consents` are planned.
- [ ] Owner approved `plan.md` and `tasks.md` prior to implementation.
