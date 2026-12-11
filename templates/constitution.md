# Project Constitution (`Spec-Fast Mode`)

> Prezekc Working Model v0.6.0 | Project Principles, Constraints & Non-Negotiables

Use this concise constitution at the start of a **Spec-Fast** project so both human owners and AI coding agents follow the same project-specific guardrails across every session.

## Document Control

| Field | Value |
|---|---|
| Project | [Project Name] |
| Track | `SPEC_FAST` |
| Version | 0.1 |
| Status | `DRAFT` \| `IN_REVIEW` \| `APPROVED` |
| Owner | [Project Owner] |
| Last Updated | [YYYY-MM-DD] |

## 1. Core Engineering Principles

1. **Scope Discipline:** Build only what is approved in `spec.md`; record scope changes explicitly (`CHG-*`).
2. **Quality & Maintainability:** Prefer readable, modular, stack-idiomatic code with *Smallest Complete Change*.
3. **Truth-in-System:** Never display compliance, encryption, or live-integration claims in UI/docs without verified backing code.
4. **Honest Evidence:** Report real executed checks (`PASS`, `FAIL`, `NOT_RUN`, `BLOCKED`). `PASS` does not replace `OWNER_APPROVED`.

## 2. Project Constraints & Standards

- **Target Platforms:** [Web / Android / iOS / API / CLI]
- **Security & Privacy Profile:** [Standard OWASP / UU PDP No. 27/2022 & PP No. 33/2026 if handling PII]
- **UX & Accessibility Baseline:** [WCAG 2.2 AA, preserve form inputs on error, human microcopy, 1–3 clicks for primary tasks]
- **Hard Boundaries:** [Explicit no-go areas, budget/quota constraints, or forbidden dependencies]

## 3. Approval & Governance

- **Responsible / Accountable Owner (`RACI`):** [Owner Name]
- **Required Gates:** Owner approval required after `spec.md` (+ `Clarify`), after `plan.md` (+ `Analyze`), and before production release.
