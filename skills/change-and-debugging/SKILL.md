---
name: change-and-debugging
description: >
  Handle bugfixes, root-cause analysis (RCA), and controlled change requests
  (CHG-*) on existing brownfield projects without restarting P01-P06.
  Preserves approved requirements baselines, evaluates downstream impact,
  applies the smallest complete fix, and verifies regression behavior.
version: 0.4.0
category: maintenance-engineering
---

# Change Control and Debugging (Brownfield Maintenance)

## Purpose

Provide a disciplined, low-overhead procedure for fixing defects and applying controlled changes to an existing codebase while protecting approved requirements, architecture decisions, and unrelated behavior.

## Activation

Use this skill when:

- Investigating a bug, failing test, runtime error, or regression.
- Evaluating or implementing a Change Request (`CHG-*`) against an existing baseline.
- Modifying an existing application where restarting full `P01-P06` discovery is unnecessary.

Do not use this skill to:

- Silently expand approved product scope under the label of a bugfix.
- Skip impact analysis when changing public APIs, database schemas, or approved requirements.
- Mark a fix as complete without reproducing and re-verifying the failing behavior.

## Preconditions

- Inspect `project-context.md`, `decisions.md`, and relevant approved baselines (`PRD`, `SRS`, `SDD`, `RTM`) if present.
- Run `python .prezekc/framework/tools/prezekc.py status --project .` (when installed) to orient quickly.
- Confirm current working tree state (`git status`) so unrelated user modifications are preserved.

## Procedure

### M01 — Classify the Request

Determine whether the work is:

1. **Defect Fix (Within Approved Baseline):** Implemented behavior violates approved SRS/SDD or expected runtime behavior.
2. **Controlled Change (`CHG-*`):** Requested behavior alters approved scope, requirements, public APIs, or data contracts.
3. **Exploratory Investigation:** Root cause or scope is still `UNKNOWN`.

If the request is a **Controlled Change**, draft a `CHG-*` record using `templates/change-request.md` and obtain explicit owner approval before modifying approved baselines or breaking contracts.

### M02 — Reproduce and Isolate Root Cause (RCA)

Before editing code:

1. Reproduce the failure with a concrete command, test case, or observable step.
2. Inspect the owning module and its callers to identify the root cause.
3. Classify findings honestly (`OBSERVED`, `DERIVED`, `ASSUMPTION`, `UNKNOWN`).
4. Avoid patching symptoms downstream when the root cause can be fixed cleanly.

### M03 — Impact Analysis

Check what else depends on the affected area:

- Approved requirements (`PRD`/`SRS`/`RTM`) and design (`SDD`/`decisions.md`).
- Related modules, API contracts, database migrations, and UI states.
- Existing automated tests and platform-specific behavior.

### M04 — Apply the Smallest Complete Change

- Edit only the files necessary to resolve the root cause or approved `CHG-*`.
- Preserve existing conventions, unrelated edits, and stable requirement identifiers.
- Add or update a regression test that fails before the fix and passes after.

### M05 — Verify and Record Evidence

1. Re-run the failing reproduction / targeted test first.
2. Run affected regression checks (or `prezekc.py check` for framework/requirement checks).
3. Record actual commands, outputs, and limitations in `verification-log.md`.
4. Update `project-context.md` or `decisions.md` if architecture or stack constraints changed.

## Quality Gate

- [ ] Root cause or approved `CHG-*` scope is clearly stated with observed evidence.
- [ ] Unapproved scope expansion is absent.
- [ ] Regression test or concrete reproduction check executed after the fix.
- [ ] Actual verification status (`PASS`, `PARTIAL`, `FAIL`, `BLOCKED`, `NOT_RUN`) is reported honestly.
- [ ] Recommended next action and owner decision question are presented.

## Failure Handling

Return `BLOCKED` when:

- The change requires breaking an approved baseline or public contract without owner approval.
- The defect cannot be reproduced and required logs or environment access are unavailable.
- A destructive operation is required without explicit authorization.
