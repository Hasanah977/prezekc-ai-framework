# Spec-Fast Engineering Workflow (`Prezekc v0.6.0`)

> Lightweight Dual-Track Alternative to Full `P01–P09` for MVPs, Solo Developers, and Rapid Delivery

Use **Spec-Fast Mode** when a full 6-document enterprise/academic suite (`System Analysis`, `Comparative Study`, `Requirement Analysis`, `PRD`, `SRS`, `RTM`, `SDD`) would be disproportionate, while still enforcing **Prezekc** discipline, clarity, stack justification, Mermaid flowcharts, fresh-eyes review, and human approval gates.

For large systems, multi-team builds, or academic/thesis deliverables requiring IEEE 29148/1016 formal traceability (`PRD → SRS → RTM → SDD`), use [`full-lifecycle.md`](full-lifecycle.md).

## Workflow Sequence

```text
1. Constitution   -> constitution.md   (project rules, quality & privacy boundaries)
        |
2. Specify        -> spec.md           (WHAT & WHY, testable acceptance criteria, PII check)
        |
3. Clarify Gate   -> update spec.md    (AI asks ambiguities/gaps before designing) -> OWNER APPROVAL
        |
4. Plan           -> plan.md           (HOW: stack rationale ADR-*, Mermaid flowchart, risks)
        |
5. Tasks          -> tasks.md          (small verifiable increments with acceptance criteria)
        |
6. Analyze Gate   -> Fresh-Eyes Audit  (cross-check constitution <-> spec <-> plan <-> tasks) -> OWNER APPROVAL
        |
7. Implement      -> Smallest Complete Change (one task at a time + UX & PDP controls as needed)
        |
8. Verify & Ship  -> verification-log.md + One-Gate Recoverable Release -> OWNER RELEASE APPROVAL
```

## Stage Rules

1. **Constitution (`constitution.md`):** Establish project-specific standards and confirm whether Personal Data (PII) is handled (triggering `skills/pdp-compliance-and-audit/SKILL.md`).
2. **Specify (`spec.md`):** Keep `spec.md` focused on user value and observable behavior — do not prematurely lock implementation details unless they are hard external constraints.
3. **Clarify Gate (Mandatory):** Stop after drafting `spec.md`, list every ambiguity (`CLQ-*`), ask the owner concise questions, and update `spec.md` with their answers before planning.
4. **Plan (`plan.md`) & Tasks (`tasks.md`):** Document language/framework/database choices + alternatives (`decisions.md`), draw the core **Mermaid System Flowchart**, log top risks (`risk-register.md` if needed), and break work into small, ordered tasks.
5. **Pre-Code Analyze Gate (Mandatory):** Perform a stateless **Fresh-Eyes Review** (*Elephant–Goldfish*) checking for contradictions, missing requirement coverage, or unapproved scope across `constitution.md`, `spec.md`, `plan.md`, and `tasks.md` before writing production code.
6. **Implement & Verify:** Execute one task at a time using relevant skills (`web-development`, `mobile-development`, `ui-design`, `code-quality`, `pdp-compliance-and-audit`, `security-review`, `testing`), record honest evidence (`PASS`/`FAIL`/`NOT_RUN`/`BLOCKED`) in `verification-log.md`, and obtain explicit owner authorization before live deployment.
