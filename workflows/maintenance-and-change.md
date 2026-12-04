# Maintenance, Debugging, and Change Workflow

> PREZEKC AI v0.4.0 | Brownfield Engineering Workflow

Use this workflow when working on an existing codebase (bugfixes, small enhancements, or controlled baseline changes) so you do not restart `P01-P06` unnecessarily.

## Entry Conditions

1. Run `python .prezekc/framework/tools/prezekc.py status --project .` (if installed) or read `project-context.md` and `decisions.md`.
2. Inspect `git status` and locate the relevant existing code and baselines.
3. Load `skills/change-and-debugging/SKILL.md` (and `skills/code-quality/SKILL.md` or `skills/security-review/SKILL.md` only when relevant).

## Workflow Stages

```text
Orient (status / project-context)
        |
        v
Classify: Defect Fix vs Controlled Change (CHG-*)
        |
        +--- If Baseline/Scope/Contract Changes ---> Draft CHG-* + Impact Analysis ---> Owner Approval
        |
        v
Reproduce & Root-Cause Analysis (RCA)
        |
        v
Smallest Complete Fix + Regression Test
        |
        v
Verify & Update Records (verification-log.md / project-context.md)
        |
        v
Report Evidence + Recommended Next Action
```

## Rules

- Do not silently expand approved PRD/SRS scope during a bugfix.
- Do not modify `.prezekc/framework/` during ordinary application work.
- Record actual test execution and unverified limitations honestly.
- Escalate to the Project Owner before breaking contracts, altering approved baselines, or running destructive operations.
