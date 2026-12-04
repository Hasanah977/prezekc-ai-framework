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
