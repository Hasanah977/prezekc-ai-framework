# Changelog

All notable changes to PREZEKC AI Framework are documented in this file.

The framework follows [Semantic Versioning](https://semver.org/) for its published releases.

## [0.1.0] - 2026-11-23

**Release status:** Pending final CI verification and release authorization.

### Added

**Governance and roles**

- Agent operating contract and engineering governance protocols.
- Six engineering role specifications.

**Engineering skills**

- System analysis.
- Comparative study.
- Requirement analysis.
- PRD generation.
- PRD-to-SRS transformation.
- System design.
- Web and mobile development.
- Testing.
- Deployment.

**Templates and workflows**

- Document templates for analysis, requirements, traceability, and system design.
- Full-lifecycle, web, and mobile delivery workflows.

**Validation and tooling**

- Structural repository and skill validation utilities.
- Requirements traceability validator.
- Markdown-to-JSON requirement extraction.
- Automated framework validation through GitHub Actions.

**Tests**

- Unit tests for structural validation, requirements validation, and document extraction.
- Simulated engineering acceptance test covering requirements and design traceability.

### Verification

The following local checks were reported successful:

| Check | Result |
|---|---|
| Framework structural validation | 0 errors, 0 warnings |
| Requirements validation | 0 errors, 0 warnings |
| Automated unit tests | 31 passed |
| Acceptance example extraction and validation | Passed |
| Git whitespace validation | Passed |

CI confirmation for the final release commit must be recorded before publication.

### Limitations

**Runtime**

- The framework does not provide an autonomous agent runtime.
- Engineering procedures require a compatible AI assistant or human operator.

**Validation**

- Markdown extraction requires the supported document structure.
- Automated validation does not replace semantic requirements review.
- Approval records are not independently authenticated.

**Delivery**

- Mobile build and production deployment capabilities depend on the target project's environment and toolchain.
- The acceptance example uses simulated project evidence and approval records.

<!-- PREZEKC-V030-EXTENSION: DO NOT DUPLICATE -->
## [0.2.0] - 2026-11-24

### Added
- Import-first PRD/SRS workflow (`docs/import-mode.md`).
- `ui-ux-flow` and `task-breakdown` skills and companion templates (12 skills total).
- `core/next-action.md` and `core/task-execution.md` protocols.
- Single-project bootstrapper `tools/prezekc.py init --project PATH`.
- Automated tests in `tests/test_v020_features.py`.

## [0.3.0] — Engineering Quality Candidate

### Added
- `ui-design`, `security-review`, and `code-quality` skills (15 total with v0.2.0).
- Engineering Quality Contract, quality review templates, and defensive security guidance.
- `tools/quality_gate.py` for **structural** validation of reported check evidence (not an automated security scan).
- Five regression tests for v0.3.0 components and evidence reporting.

### Enhanced
- Context-sensitive Clean Architecture, Modern Code, safe refactoring, stack-aware TDD and regression checks.
- UI responsiveness/accessibility review and authorized security review workflows.
- Lightweight, human-guided, evidence-based task handoffs.

### Preserved
- Import-first PRD/SRS, distinct owner approvals, SDD, UI/UX Flow, Task Breakdown, and P01–P09.

**Status:** candidate until validation, actual-project acceptance review, and owner release approval are complete.

## [0.4.0] - 2026-12-05

### Added
- **Continuity & change-control templates:** `templates/project-context.md`, `templates/decisions.md` (ADR), `templates/verification-log.md`, and `templates/change-request.md` (`CHG-*`).
- **Brownfield maintenance:** `skills/change-and-debugging/SKILL.md` (16 skills total) and `workflows/maintenance-and-change.md` for bugfixes, root-cause analysis (RCA), and controlled `CHG-*` changes without restarting `P01–P06`.
- **Expanded zero-dependency CLI (`tools/prezekc.py`):**
  - `status --project PATH [--max-bytes 1500]` — compact session-start snapshot of active phase, detected baselines, continuity records, and git state.
  - `check [--project PATH] [--strict] [--quality-report PATH]` — unified validation command with head-tail folded failure output.
  - `upgrade --project PATH` — non-invasive upgrade of `.prezekc/framework/` that preserves root entry files and project artifacts.
  - `init --target agents|claude|cursor|copilot|all` — multi-assistant entry-point adapters with a compact 1-screen skill routing table.
- **Automated tests:** `tests/test_v040_features.py` covering new templates, skill frontmatter, SDD additions, and all new CLI commands.

### Enhanced
- **Pre-coding design discipline (`P06`):** `templates/system-design.md` and `skills/system-design/SKILL.md` now require explicit **Technology Stack & Justification** (language, framework, database, alternatives, ADR refs) and a **System Flowchart** (Mermaid default + optional `.png`/`.svg` image slot) prior to implementation (`P07`).
- **Documentation & validator:** Updated `tools/validate_framework.py` (`--strict` now verifies all 16 skills and 13 templates), `AGENTS.md`, `FRAMEWORK.md`, `docs/installation.md`, and `README.md`.

### Preserved
- `P01–P09`, six engineering roles, import-first PRD/SRS, distinct human approval gates, and all v0.1.0–v0.3.0 skills and validators.

### Inspiration Note
- Session-start snapshot, compact routing table, unified folded checks, and non-invasive upgrade concepts were informed by public documentation of [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast). All code and documentation in PREZEKC were independently authored in Python stdlib and Markdown.

## [0.5.0] - 2026-12-06

**Working Model Name:** `Prezekc` · **Effective Date:** `2026-12-06`

### Added
- **Formalized `Prezekc` Working Model Identity Protocol:** Mandatory opening banner (`Prezekc Working Model v0.5.0`) and closing summary with verification state, active version, and effective date (`2026-12-06`), plus conditional PICO v4.3 cross-agent bridge (`claude/STATUS.md` detection in `prezekc.py status`).
- **Cognitive Model Tiering & Sunset Guard:** Operational guidance for routing tasks across Deep/Architect (e.g., *Gemini 4 Carbon* / *Opus*), Daily Builder (e.g., *Gemini 4 Neon* / *Sonnet*), and Fast/Verifier (e.g., *Gemini 4 Hydrogen / Flash*) tiers while prohibiting hardcoded retired model IDs.
- **Elephant–Goldfish Review Pattern:** Explicit separation between the long-context author session (*Elephant*) and stateless read-only *Fresh-Eyes Review* (*Goldfish*) prior to baseline and release approvals.
- **Ready-to-use Master Prompt:** Added `docs/master-prompt.md` for `Prezekc v0.5.0`.
- **Automated regression suite:** Added `tests/test_v050_features.py`.

### Enhanced
- **Three-Tier Authority & Truth-in-System (`AGENTS.md`, `core/verification.md`):** Clear `Zero-Friction` vs `Baseline-Gated` vs `Hard-Stop` boundaries, plus mandatory Claim–Code Parity prohibiting unbacked compliance/security badges in UI or docs.
- **Field-Tested UX, Anti-Slop & Live Browser Verification (`skills/ui-design`, `templates/ui-design-review.md`):** Consolidated form input preservation on error, password/document reuse ergonomics (`>= 48x48px` targets), human microcopy (`ux-copy`), WCAG 2.2 checks, and runtime browser inspection (`browser` subagent / `chrome-devtools-mcp`) without splitting into redundant UI micro-skills.
- **Standards-Grounded Security & One-Gate Deployment (`skills/security-review`, `skills/deployment`, `skills/prd-to-srs`, `skills/system-design`):** Grounded in IEEE 29148, IEEE 1016, ISO/IEC 25010, WCAG 2.2, OWASP ASVS/Top 10/MCP Security, and UU PDP/GDPR principles; added Apache/Nginx path blocking, Anti-IDOR gated uploads, webhook HMAC/`Idempotency-Key` checks, and `preflight + backup + rollback` release preparation.

### Removed / Cleaned Up
- Removed obsolete untracked v0.3.0 patcher leftovers (`apply_update.py`, `PACKAGE-INSTRUCTIONS.md`, `README-SECTION.md`, `EXAMPLE-QUALITY-REPORT.json`) and superseded `docs/v0.3.0-release-notes.md`.
- Relocated root `ACCEPTANCE-README.md` to `examples/acceptance/README.md` to keep repository root clean.
- Replaced obsolete `v0.1.0` "not yet implemented" statements in `FRAMEWORK.md` that contradicted active `tools/` validators.

### Inspiration & Attribution
- Informed by comparative study of [ipalalloi/model-kerja-ai](https://github.com/ipalalloi/model-kerja-ai) (PiGO v14.2, PICO v4.3, PIOM-SDCM v0.9), [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model), [cbrock84/headcount](https://github.com/cbrock84/headcount), [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp), and modern UI/UX anti-slop practices. All Prezekc specifications and Python stdlib tools remain independently authored and technology-agnostic.

## [0.6.0] - 2026-12-11

**Working Model Name:** `Prezekc` · **Effective Date:** `2026-12-11`

### Added
- **Dual-Track `Spec-Fast Mode` & Pre-Code Gates:**
  - Added `workflows/spec-fast.md` and starter templates `templates/constitution.md`, `templates/spec.md`, and `templates/plan.md` for lightweight MVP/solo delivery alongside formal `P01–P09`.
  - Formalized two explicit gates across both tracks: **Clarify Gate** (resolve specification ambiguities `CLQ-*` prior to architectural design) and **Pre-Code Analyze Gate** (stateless *Fresh-Eyes* cross-artifact audit before coding).
- **On-Demand Personal Data Protection & Audit Trail (Skill #17):**
  - Added `skills/pdp-compliance-and-audit/SKILL.md` and `templates/pdp-audit-checklist.md` aligned with **UU PDP No. 27/2022 & PP No. 33/2026** (effective 16 January 2027): AES-256-GCM field encryption with `.env`/Keystore key isolation (`key_version`), HMAC-SHA256 blind indexes for searchable/unique columns, UTC append-only `audit_logs` with PII masking, explicit unchecked opt-in `user_consents`, and data subject rights (access/export, rectification, erasure/anonymization).
- **IT Governance, Feasibility & Risk Management (Skill #18):**
  - Added `skills/governance-and-risk/SKILL.md` and `templates/risk-register.md` introducing RACI accountability, KPI alignment, TELOS feasibility, and ISO 31000 4T risk tracking (`Treat`, `Transfer`, `Tolerate`, `Terminate`).
- **Automated tests:** Added `tests/test_v060_features.py`.

### Enhanced
- **User Delight & Ergonomic UX:** Upgraded `skills/ui-ux-flow/SKILL.md`, `skills/ui-design/SKILL.md`, and `skills/testing/SKILL.md` with the 5 operational laws of systems users love (1–3 click primary journeys, perceived performance & double-submit guards, Forgiving UX with preserved form inputs, guided empty states & human language, and real usability/UAT checks in `P08`).
- **Deep Analysis:** Upgraded `skills/system-analysis/SKILL.md` with 5-Whys, As-Is vs To-Be comparison, TELOS feasibility, PII identification, and RACI/KPI alignment.
- **CLI & Validator:** Upgraded `tools/prezekc.py` (`init --mode full|spec-fast`, Dual-Track detection in `status`, updated v0.6.0 routing entry point) and `tools/validate_framework.py` (`--strict` now validates all **18 skills** and **18 strict templates**, **21 templates** total).
- **Documentation:** Updated `AGENTS.md`, `FRAMEWORK.md`, `README.md`, `docs/installation.md`, and `docs/master-prompt.md` to `Prezekc v0.6.0` (`2026-12-11`).

### Inspiration Note
- Dual-Track `constitution / spec / clarify / plan / tasks / analyze / implement` workflow concepts were informed by [GitHub Spec Kit](https://github.com/github/spec-kit) and adapted independently into Prezekc's governance and traceability model.
