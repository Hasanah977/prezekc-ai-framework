"""PREZEKC v0.4.0 continuity, SDD pre-coding gate, and CLI feature tests."""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / 'tools' / 'prezekc.py'


class V040FeatureTests(unittest.TestCase):
    def test_continuity_templates_and_maintenance_workflow(self):
        for rel in (
            'templates/project-context.md',
            'templates/decisions.md',
            'templates/verification-log.md',
            'templates/change-request.md',
            'workflows/maintenance-and-change.md',
        ):
            self.assertTrue((ROOT / rel).is_file(), rel)

    def test_change_and_debugging_skill_frontmatter(self):
        skill = (ROOT / 'skills' / 'change-and-debugging' / 'SKILL.md').read_text(encoding='utf-8')
        self.assertTrue(skill.startswith('---\n'))
        self.assertIn('name: change-and-debugging', skill)
        self.assertIn('version: 0.4.0', skill)

    def test_sdd_contains_stack_justification_and_mermaid_flowchart(self):
        sdd = (ROOT / 'templates' / 'system-design.md').read_text(encoding='utf-8')
        self.assertIn('### 4.5 Technology Stack and Justification', sdd)
        self.assertIn('```mermaid', sdd)
        self.assertIn('flowchart TD', sdd)

    def test_init_multi_target_adapters(self):
        with tempfile.TemporaryDirectory() as t:
            project = Path(t) / 'app'
            project.mkdir()
            run = subprocess.run(
                [sys.executable, str(CLI), 'init', '--project', str(project), '--target', 'all'],
                capture_output=True, text=True,
            )
            self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
            for rel in (
                'AGENTS.md',
                'CLAUDE.md',
                '.cursor/rules/prezekc.mdc',
                '.github/copilot-instructions.md',
            ):
                target_file = project / rel
                self.assertTrue(target_file.is_file(), rel)
                self.assertIn('Compact Skill Routing', target_file.read_text(encoding='utf-8'))

    def test_upgrade_is_non_invasive(self):
        with tempfile.TemporaryDirectory() as t:
            project = Path(t) / 'app'
            project.mkdir()
            init_run = subprocess.run(
                [sys.executable, str(CLI), 'init', '--project', str(project)],
                capture_output=True, text=True,
            )
            self.assertEqual(init_run.returncode, 0, init_run.stdout + init_run.stderr)

            custom_agents = '# Custom project rules\n'
            (project / 'AGENTS.md').write_text(custom_agents, encoding='utf-8')
            (project / 'decisions.md').write_text('# ADR-001\n', encoding='utf-8')
            marker = project / '.prezekc' / 'framework' / 'STALE_MARKER.txt'
            marker.write_text('old', encoding='utf-8')

            up_run = subprocess.run(
                [sys.executable, str(CLI), 'upgrade', '--project', str(project)],
                capture_output=True, text=True,
            )
            self.assertEqual(up_run.returncode, 0, up_run.stdout + up_run.stderr)
            self.assertFalse(marker.exists())
            self.assertEqual((project / 'AGENTS.md').read_text(encoding='utf-8'), custom_agents)
            self.assertEqual((project / 'decisions.md').read_text(encoding='utf-8'), '# ADR-001\n')

    def test_status_snapshot_and_byte_budget(self):
        with tempfile.TemporaryDirectory() as t:
            project = Path(t) / 'app'
            project.mkdir()
            subprocess.run(
                [sys.executable, str(CLI), 'init', '--project', str(project)],
                capture_output=True, text=True, check=True,
            )
            (project / 'project-context.md').write_text(
                '# Project Context\n| Active Phase | P06 |\n', encoding='utf-8'
            )
            (project / 'decisions.md').write_text('# Decisions\n', encoding='utf-8')

            run = subprocess.run(
                [sys.executable, str(CLI), 'status', '--project', str(project), '--max-bytes', '1500'],
                capture_output=True, text=True,
            )
            self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
            self.assertLessEqual(len(run.stdout.encode('utf-8')), 1500)
            self.assertIn('mode: installed-project', run.stdout)
            self.assertIn('phase: P06', run.stdout)
            self.assertIn('project-context: project-context.md', run.stdout)
            self.assertIn('decisions: decisions.md', run.stdout)

    def test_unified_check_on_installed_project(self):
        with tempfile.TemporaryDirectory() as t:
            project = Path(t) / 'app'
            project.mkdir()
            subprocess.run(
                [sys.executable, str(CLI), 'init', '--project', str(project)],
                capture_output=True, text=True, check=True,
            )
            run = subprocess.run(
                [sys.executable, str(CLI), 'check', '--project', str(project), '--strict'],
                capture_output=True, text=True,
            )
            self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
            self.assertIn('framework-structure: PASS', run.stdout)
            self.assertIn('framework-tests: NOT_RUN', run.stdout)
            self.assertIn('OVERALL: PASS', run.stdout)


if __name__ == '__main__':
    unittest.main()
