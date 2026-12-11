# Install PREZEKC in a Single Project

PREZEKC is a repository-based engineering framework. It is **not** an npm package, PyPI package, or autonomous AI runtime.

## Requirements

- Git and Python 3.12+ for the documented tools.
- An AI coding assistant capable of reading local project files.
- The PREZEKC repository cloned locally.

## Preferred: Bootstrap a Separate Project

From the framework repository:

```powershell
python tools/prezekc.py init --project "D:\Projects\my-app"
```

Choose the workflow track with `--mode` (`full` for formal `P01–P09`, or `spec-fast` for lightweight `constitution.md` / `spec.md` / `plan.md` / `tasks.md`):

```powershell
python tools/prezekc.py init --project "D:\Projects\my-app" --mode spec-fast
```

To generate entry-point adapters for specific AI coding assistants (or all supported assistants):

```powershell
python tools/prezekc.py init --project "D:\Projects\my-app" --target agents   # AGENTS.md (default)
python tools/prezekc.py init --project "D:\Projects\my-app" --target claude   # CLAUDE.md
python tools/prezekc.py init --project "D:\Projects\my-app" --target cursor   # .cursor/rules/prezekc.mdc
python tools/prezekc.py init --project "D:\Projects\my-app" --target copilot  # .github/copilot-instructions.md
python tools/prezekc.py init --project "D:\Projects\my-app" --target all      # All of the above
```

This command creates `.prezekc/framework/` as a local copy of the framework instructions and tool set, and creates the selected entry-point file(s) with a compact skill routing table only if they do not already exist. Existing project files are never overwritten.

## Start an Agent Session

Open **only** the target project folder in VS Code, Antigravity, Cursor, or another compatible IDE. Ask the agent:

```text
Use PREZEKC in .prezekc/framework.
1. Run `python .prezekc/framework/tools/prezekc.py status --project .` first.
2. Read AGENTS.md (or the matching assistant entry file) and load only the skill needed for our current task.
3. Inspect existing project baselines and changes before acting.
4. Do not auto-approve documents or proceed past a gated decision.
5. Report real verification evidence and recommend one next step.
```

Agent discovery rules differ across platforms. Entry-point files are helpful, but **automatic activation is not guaranteed**; explicitly reference them if the assistant does not load them.

## Session Status and Verification

Get a compact session-start snapshot (`< 1.5 KB` by default):

```powershell
python .prezekc/framework/tools/prezekc.py status --project .
```

Run unified framework checks with folded failure output:

```powershell
python .prezekc/framework/tools/prezekc.py check --project . --strict
```

Run requirements tools from the project root with appropriate relative paths. See [Import Mode](import-mode.md).

## Upgrading an Existing Project

To update `.prezekc/framework/` to a newer PREZEKC release without touching your root `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/`, or project artifacts (`PRD`, `SRS`, `SDD`, `decisions.md`, etc.):

```powershell
python tools/prezekc.py upgrade --project "D:\Projects\my-app"
```
