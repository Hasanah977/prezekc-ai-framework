#!/usr/bin/env python3
"""PREZEKC project CLI (init, upgrade, status, check). Python standard library only.

Usage:
  python tools/prezekc.py init --project PATH [--target agents|claude|cursor|copilot|all]
  python tools/prezekc.py upgrade --project PATH
  python tools/prezekc.py status --project PATH [--max-bytes 1500]
  python tools/prezekc.py check [--project PATH] [--strict] [--quality-report PATH]
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SOURCE_DIRS = ('agents', 'core', 'rules', 'skills', 'templates', 'workflows', 'tools', 'docs')
SOURCE_FILES = ('AGENTS.md', 'FRAMEWORK.md', 'README.md', 'CHANGELOG.md')
IGNORE_PATTERNS = shutil.ignore_patterns('__pycache__', '.pytest_cache', 'build', '*.pyc')

ROUTING_BODY = '''# Prezekc — Project Agent Entry Point (v0.5.0 · Effective: 2026-12-06)

This project uses the **Prezekc** working model (`PREZEKC AI Framework v0.5.0`).

## Identity Stamp & Boundaries

- **Open every task response with:** `> 🛡️ **Prezekc Working Model v0.5.0** *(Effective: 2026-12-06)*`
- **Close every task response with:** `> ⚡ **Prezekc v0.5.0** *(Berlaku: 2026-12-06)* · **Ringkasan:** <hasil> · **Verifikasi:** <PASS/PARTIAL/FAIL/BLOCKED/NOT_RUN>`
- **Three-Tier Authority:** Autonomous internal edits/checks (`Tier 1`); owner review on PRD/SRS/SDD/UI direction (`Tier 2`); hard stop requiring explicit owner authorization before production deploy, breaking contracts, destructive DB/git ops, or external data exposure (`Tier 3`).

## Start of Session

1. Run `python .prezekc/framework/tools/prezekc.py status --project .` (or read `project-context.md`, `decisions.md`, and `claude/STATUS.md` if present) before scanning the whole repository.
2. Read `.prezekc/framework/AGENTS.md` for authoritative operating rules, cognitive model tiering, and Truth-in-System parity.
3. Load only the role and `SKILL.md` needed for the active task; run a stateless **Fresh-Eyes Review** before major baseline approvals.
4. Reuse approved PRD, SRS, SDD, and UI/UX Flow artifacts; never regenerate or overwrite them without owner permission.
5. Never fabricate approvals, test results, stakeholder evidence, compliance badges, or project progress.
6. Do not modify `.prezekc/framework/` during ordinary application work.

## Compact Skill Routing

| Active Task | Load Skill / Workflow | Key Records |
|---|---|---|
| Discovery / Requirements (`P01-P04`) | `system-analysis`, `comparative-study`, `requirement-analysis`, `prd-generation` | `project-context.md`, `prd.md` |
| SRS & Traceability (`P05`) | `prd-to-srs` | Approved `prd.md`, `srs.md`, `rtm.md` |
| Architecture, Stack & Flowchart (`P06`) | `system-design`, `ui-ux-flow`, `task-breakdown` | `system-design.md`, `decisions.md`, `tasks.md` |
| Implementation (`P07`) | `web-development` / `mobile-development` + `code-quality` | Approved `system-design.md`, `tasks.md` |
| UI / Security / Testing (`P08`) | `ui-design`, `security-review`, `testing` | `verification-log.md` |
| Bugfix / Change Request (`CHG-*`) | `change-and-debugging` + `workflows/maintenance-and-change.md` | `change-request.md`, `decisions.md`, `verification-log.md` |
| Release (`P09`) | `deployment` | `verification-log.md` + Owner release approval |

After meaningful task completion, report completed work, actual verification evidence (`PASS`/`FAIL`/`NOT_RUN`/`BLOCKED`), limitations, one recommended next action, and a decision question.
'''

CURSOR_FRONTMATTER = '''---
description: PREZEKC AI Framework operating rules and compact skill routing
alwaysApply: true
---

'''

TARGET_PATHS: dict[str, tuple[Path, str]] = {
    'agents': (Path('AGENTS.md'), ROUTING_BODY),
    'claude': (Path('CLAUDE.md'), ROUTING_BODY),
    'cursor': (Path('.cursor/rules/prezekc.mdc'), CURSOR_FRONTMATTER + ROUTING_BODY),
    'copilot': (Path('.github/copilot-instructions.md'), ROUTING_BODY),
}

TRACKED_RECORDS = (
    ('project-context', ('project-context.md',)),
    ('decisions', ('decisions.md',)),
    ('tasks', ('tasks.md',)),
    ('verification-log', ('verification-log.md',)),
    ('change-request', ('change-request.md',)),
    ('pico-status', ('STATUS.md',)),
    ('prd', ('prd.md', 'PRD.md')),
    ('srs', ('srs.md', 'SRS.md')),
    ('rtm', ('rtm.md', 'requirement-traceability-matrix.md')),
    ('sdd', ('system-design.md', 'sdd.md', 'SDD.md')),
    ('ui-ux-flow', ('ui-ux-flow.md',)),
)


def _copy_framework(source: Path, destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=False)
    for dirname in SOURCE_DIRS:
        source_dir = source / dirname
        if source_dir.is_dir():
            shutil.copytree(source_dir, destination / dirname, ignore=IGNORE_PATTERNS)
    for filename in SOURCE_FILES:
        if (source / filename).is_file():
            shutil.copy2(source / filename, destination / filename)


def _validate_paths(project: Path, source: Path) -> str | None:
    if not project.is_dir():
        return f'Project directory does not exist: {project}'
    if not (source / 'AGENTS.md').is_file() or not (source / 'tools' / 'validate_framework.py').is_file():
        return 'Run from an unpacked PREZEKC framework repository.'
    if project == source or source in project.parents or project in source.parents:
        return 'Source and target directories must be separate; no files copied.'
    return None


def _write_targets(project: Path, target: str) -> None:
    keys = list(TARGET_PATHS.keys()) if target == 'all' else [target]
    for key in keys:
        rel_path, content = TARGET_PATHS[key]
        entry = project / rel_path
        if entry.exists():
            print(f'NOTICE: Existing {rel_path.as_posix()} preserved. Add PREZEKC reference manually.')
        else:
            entry.parent.mkdir(parents=True, exist_ok=True)
            entry.write_text(content, encoding='utf-8')
            print(f'CREATED: {rel_path.as_posix()}')


def init(project: Path, source: Path, target: str = 'agents') -> int:
    project = project.resolve()
    source = source.resolve()
    error = _validate_paths(project, source)
    if error:
        print(f'ERROR: {error}', file=sys.stderr)
        return 2
    destination = project / '.prezekc' / 'framework'
    if destination.exists():
        print(f'ERROR: Framework target already exists; no files overwritten: {destination}', file=sys.stderr)
        return 2
    destination.parent.mkdir(parents=True, exist_ok=True)
    try:
        _copy_framework(source, destination)
    except Exception as exc:
        shutil.rmtree(destination, ignore_errors=True)
        print(f'ERROR: Bootstrap failed: {exc}', file=sys.stderr)
        return 2
    _write_targets(project, target)
    print(f'INSTALLED: {destination}')
    print('NEXT: Run `python .prezekc/framework/tools/prezekc.py status --project .` and open your project folder.')
    return 0


def upgrade(project: Path, source: Path) -> int:
    project = project.resolve()
    source = source.resolve()
    error = _validate_paths(project, source)
    if error:
        print(f'ERROR: {error}', file=sys.stderr)
        return 2
    destination = project / '.prezekc' / 'framework'
    if not destination.is_dir():
        print(f'ERROR: No existing PREZEKC installation found at {destination}. Run `init` first.', file=sys.stderr)
        return 2
    staging = Path(tempfile.mkdtemp(prefix='prezekc-upgrade-', dir=destination.parent))
    staged_fw = staging / 'framework'
    backup = destination.parent / '.framework-upgrade-backup'
    try:
        _copy_framework(source, staged_fw)
        if backup.exists():
            shutil.rmtree(backup)
        destination.rename(backup)
        try:
            staged_fw.rename(destination)
        except Exception:
            if backup.exists() and not destination.exists():
                backup.rename(destination)
            raise
        shutil.rmtree(backup, ignore_errors=True)
    except Exception as exc:
        print(f'ERROR: Upgrade failed (existing installation preserved): {exc}', file=sys.stderr)
        return 2
    finally:
        shutil.rmtree(staging, ignore_errors=True)
    print(f'UPGRADED: {destination}')
    print('PRESERVED: Root agent entry files and all project artifacts were not modified.')
    return 0


def _find_record(project: Path, filenames: tuple[str, ...]) -> Path | None:
    search_dirs = [project, project / 'docs', project / 'specs', project / '.prezekc', project / 'claude']
    for directory in search_dirs:
        if not directory.is_dir():
            continue
        for name in filenames:
            candidate = directory / name
            if candidate.is_file():
                return candidate
    return None


def _extract_field(path: Path, pattern: str) -> str | None:
    try:
        text = path.read_text(encoding='utf-8-sig')[:4000]
    except OSError:
        return None
    match = re.search(pattern, text, re.IGNORECASE | re.MULTILINE)
    if not match:
        return None
    value = match.group(1).strip().strip('`')
    return value or None


def _git_summary(project: Path) -> str:
    try:
        branch = subprocess.run(
            ['git', 'rev-parse', '--abbrev-ref', 'HEAD'],
            cwd=project, capture_output=True, text=True, timeout=3,
        )
        if branch.returncode != 0:
            return 'not a git repository'
        status = subprocess.run(
            ['git', 'status', '--porcelain'],
            cwd=project, capture_output=True, text=True, timeout=3,
        )
        dirty = len([ln for ln in status.stdout.splitlines() if ln.strip()])
        return f'branch={branch.stdout.strip()}, dirty={dirty}'
    except (OSError, subprocess.TimeoutExpired):
        return 'unavailable'


def status(project: Path, max_bytes: int = 1500) -> int:
    project = project.resolve()
    if not project.is_dir():
        print(f'ERROR: Project directory does not exist: {project}', file=sys.stderr)
        return 2

    installed = (project / '.prezekc' / 'framework' / 'AGENTS.md').is_file()
    is_fw_repo = (project / 'tools' / 'validate_framework.py').is_file() and (project / 'AGENTS.md').is_file()
    mode = 'installed-project' if installed else ('framework-repo' if is_fw_repo else 'uninitialized')

    lines = [
        f'PREZEKC STATUS SNAPSHOT ({project.name})',
        f'mode: {mode} | git: {_git_summary(project)}',
    ]

    found_records: list[str] = []
    missing_core: list[str] = []
    active_phase = 'UNSPECIFIED'
    for label, names in TRACKED_RECORDS:
        hit = _find_record(project, names)
        if hit:
            rel = hit.relative_to(project).as_posix()
            doc_status = _extract_field(hit, r'\|\s*Status\s*\|\s*([^|\n]+)\|')
            if label == 'project-context':
                phase = _extract_field(hit, r'\|\s*Active Phase\s*\|\s*([^|\n]+)\|')
                if phase:
                    active_phase = phase
            suffix = f' [{doc_status}]' if doc_status else ''
            found_records.append(f'{label}: {rel}{suffix}')
        elif label in ('project-context', 'decisions', 'prd', 'srs', 'sdd'):
            missing_core.append(label)

    lines.append(f'phase: {active_phase}')
    lines.append('records:')
    if found_records:
        for item in found_records:
            lines.append(f'  - {item}')
    else:
        lines.append('  - none detected')
    if missing_core:
        lines.append(f'missing_recommended: {", ".join(missing_core)}')

    output = '\n'.join(lines) + '\n'
    encoded = output.encode('utf-8')
    if max_bytes > 0 and len(encoded) > max_bytes:
        notice = b'\n...[truncated to max_bytes]\n'
        cutoff = max(0, max_bytes - len(notice))
        output = encoded[:cutoff].decode('utf-8', errors='ignore') + notice.decode('utf-8')
    sys.stdout.write(output)
    return 0


def _fold_output(text: str, head: int = 4, tail: int = 4) -> str:
    lines = [ln.rstrip() for ln in text.strip().splitlines() if ln.strip()]
    if not lines:
        return '(no output)'
    if len(lines) <= head + tail:
        return '\n'.join(f'    {ln}' for ln in lines)
    omitted = len(lines) - head - tail
    folded = lines[:head] + [f'... ({omitted} line(s) folded) ...'] + lines[-tail:]
    return '\n'.join(f'    {ln}' for ln in folded)


def check(project: Path | None, source: Path, strict: bool = False, quality_report: Path | None = None) -> int:
    target = (project or source).resolve()
    if not target.is_dir():
        print(f'ERROR: Directory does not exist: {target}', file=sys.stderr)
        return 2

    fw_root = target / '.prezekc' / 'framework'
    if not fw_root.is_dir():
        fw_root = target if (target / 'tools' / 'validate_framework.py').is_file() else source.resolve()

    results: list[tuple[str, str, str]] = []
    failed = False

    # 1. Framework structural validation
    validator = fw_root / 'tools' / 'validate_framework.py'
    if validator.is_file():
        cmd = [sys.executable, str(validator), '--root', str(fw_root)]
        if strict:
            cmd.append('--strict')
        run = subprocess.run(cmd, capture_output=True, text=True)
        ok = run.returncode == 0
        results.append(('framework-structure', 'PASS' if ok else 'FAIL', run.stdout + run.stderr))
        if not ok:
            failed = True
    else:
        results.append(('framework-structure', 'BLOCKED', f'Validator not found: {validator}'))

    # 2. Framework unit tests (only when checking the framework repo itself)
    tests_dir = target / 'tests'
    if tests_dir.is_dir() and (target / 'tools' / 'validate_framework.py').is_file():
        run = subprocess.run(
            [sys.executable, '-m', 'unittest', 'discover', '-s', str(tests_dir)],
            cwd=target, capture_output=True, text=True,
        )
        ok = run.returncode == 0
        results.append(('framework-tests', 'PASS' if ok else 'FAIL', run.stdout + run.stderr))
        if not ok:
            failed = True
    else:
        results.append(('framework-tests', 'NOT_RUN', 'Target is an application directory; run app-specific tests separately.'))

    # 3. Optional quality evidence gate
    if quality_report is not None:
        gate = fw_root / 'tools' / 'quality_gate.py'
        if gate.is_file():
            run = subprocess.run([sys.executable, str(gate), str(quality_report)], capture_output=True, text=True)
            ok = run.returncode == 0
            results.append(('quality-report', 'PASS' if ok else 'FAIL', run.stdout + run.stderr))
            if not ok:
                failed = True
        else:
            results.append(('quality-report', 'BLOCKED', f'Quality gate script not found: {gate}'))

    print('PREZEKC UNIFIED CHECK SUMMARY')
    for name, state, detail in results:
        print(f'- {name}: {state}')
        if state != 'PASS':
            print(_fold_output(detail))
        else:
            last = [ln.strip() for ln in detail.splitlines() if ln.strip()]
            if last:
                print(f'    {last[-1]}')

    overall = 'FAIL' if failed else 'PASS'
    print(f'OVERALL: {overall}')
    return 1 if failed else 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description='PREZEKC AI project CLI (init, upgrade, status, check)')
    sub = parser.add_subparsers(dest='command', required=True)

    p_init = sub.add_parser('init', help='Install PREZEKC reference into an existing project directory')
    p_init.add_argument('--project', required=True, type=Path, help='Existing target project directory')
    p_init.add_argument(
        '--target',
        choices=('agents', 'claude', 'cursor', 'copilot', 'all'),
        default='agents',
        help='Assistant entry-point adapter to generate (default: agents)',
    )

    p_upgrade = sub.add_parser('upgrade', help='Non-invasively upgrade .prezekc/framework in an existing project')
    p_upgrade.add_argument('--project', required=True, type=Path, help='Existing project directory with .prezekc/framework')

    p_status = sub.add_parser('status', help='Print a compact session-start snapshot of project baselines and state')
    p_status.add_argument('--project', required=True, type=Path, help='Target project directory')
    p_status.add_argument('--max-bytes', type=int, default=1500, help='Maximum snapshot size in bytes (default: 1500)')

    p_check = sub.add_parser('check', help='Run unified PREZEKC validation checks with compact folded output')
    p_check.add_argument('--project', type=Path, default=None, help='Target project or framework directory')
    p_check.add_argument('--strict', action='store_true', help='Pass --strict to framework validator')
    p_check.add_argument('--quality-report', type=Path, default=None, help='Optional JSON quality report to validate')

    args = parser.parse_args(argv)
    source = Path(__file__).resolve().parents[1]
    if args.command == 'init':
        return init(args.project, source, target=args.target)
    if args.command == 'upgrade':
        return upgrade(args.project, source)
    if args.command == 'status':
        return status(args.project, max_bytes=args.max_bytes)
    if args.command == 'check':
        return check(args.project, source, strict=args.strict, quality_report=args.quality_report)
    return 2


if __name__ == '__main__':
    raise SystemExit(main())
