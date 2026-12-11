---
name: governance-and-risk
description: >
  Apply proportionate IT governance (business alignment, KPIs, RACI ownership),
  feasibility analysis (TELOS), structured risk management (ISO 31000 Risk
  Register with 4T mitigation), and pre-coding Clarify/Analyze governance gates.
  Use during discovery, architecture planning, change assessment, or risk audits.
version: 0.6.0
category: governance-and-analysis
---

# IT Governance, Feasibility & Risk Management

## Purpose

Ensure every software initiative stays aligned with organizational goals, has unambiguous human accountability, evaluates feasibility before investment, and manages technical, operational, security, privacy, and user-adoption risks systematically.

**Standards Grounding:** Proportionate principles from **ISO 31000** (Risk Management), **COBIT / RACI** (IT Governance & Accountability), and **TELOS** feasibility analysis — scaled to project size without corporate bureaucracy.

## Activate When

- Starting a new project (`P01–P03` or `Spec-Fast` Constitution) to align goals, KPIs, and decision ownership.
- Reviewing architecture (`P06` / `plan.md`), high-impact change requests (`CHG-*`), or release readiness (`P09`).
- The owner requests a structured risk assessment, feasibility check, or governance review.

## Core Pillars

### 1. IT Governance & Accountability (`RACI` + KPI Alignment)

- **Value Alignment:** Every major capability must trace to a real user or organizational problem and an observable success metric (KPI), not feature bloat.
- **Clear Ownership (`RACI`):** Identify who is **R**esponsible (executes), **A**ccountable (single human owner who approves gates), **C**onsulted (domain/legal/stakeholders), and **I**nformed. AI assistants never hold the **A (Accountable)** role.

### 2. Feasibility & Root-Cause Rigor (`TELOS` + `5-Whys`)

Before committing to implementation, evaluate proportionate feasibility across **TELOS**:
- **T — Technical:** Is the proposed stack/integration realistic for team skills and infrastructure?
- **E — Economic:** Are hosting, third-party APIs, AI quotas, and maintenance costs sustainable?
- **L — Legal & Privacy:** Are UU PDP / PP 33/2026, licensing, and institutional policies satisfied?
- **O — Operational & Adoption:** Will real users actually adopt and enjoy using the workflow?
- **S — Schedule:** Is the scope achievable in iterative increments within the real timeline?

### 3. Risk Management (`ISO 31000` Lightweight Cycle)

Maintain [`templates/risk-register.md`](../../templates/risk-register.md) for nontrivial projects:
1. **Identify:** Technical (SPOF, lock-in, migration failure), Security/Privacy (PII breach, IDOR), Operational (downtime, backup gaps), and Product/Adoption (complex UX, stakeholder resistance).
2. **Assess:** Qualitative **Likelihood** (`LOW` / `MEDIUM` / `HIGH`) × **Impact** (`LOW` / `MEDIUM` / `HIGH`) → Risk Level (`LOW` / `MEDIUM` / `HIGH` / `CRITICAL`). Never fabricate arbitrary numerical percentages.
3. **Treat (4T Strategy):**
   - **Treat (Mitigate):** Concrete engineering or UX control reducing likelihood/impact.
   - **Transfer:** Insurance, managed platform SLA, or external compliant processor.
   - **Tolerate (Accept):** Explicit owner sign-off for low residual risk.
   - **Terminate (Avoid):** Drop or redesign the risky scope/integration.
4. **Monitor:** Re-check open risks at `Pre-Code Analyze Gate`, `P08`, and `P09`.

### 4. Dual-Track Pre-Code Governance Gates

Enforce both gates across **Full Engineering (`P01–P09`)** and **Spec-Fast Mode**:
- **Clarify Gate:** Resolve requirement ambiguities (`CLQ-*`) with the owner before architectural design.
- **Pre-Code Analyze Gate:** Run a stateless *Fresh-Eyes* cross-check (`spec/SRS` ↔ `plan/SDD` ↔ `tasks.md` ↔ `risk-register.md`) before writing production code.

## Output

Produce or update [`templates/risk-register.md`](../../templates/risk-register.md), summarize top risks and feasibility findings concisely, and present one concrete owner decision.
