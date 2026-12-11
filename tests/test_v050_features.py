"""Prezekc Working Model v0.5.0 verification and regression tests."""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / 'tools' / 'prezekc.py'


class V050FeatureTests(unittest.TestCase):
    def test_prezekc_v050_identity_and_governance_in_agents(self):
        agents = (ROOT / 'AGENTS.md').read_text(encoding='utf-8')
        self.assertIn('PREZEKC-V050-EXTENSION', agents)
        self.assertIn('Prezekc Working Model', agents)
        self.assertIn('Three-Tier Authority', agents)
        self.assertIn('Elephant–Goldfish Review Pattern', agents)
        self.assertIn('Cognitive Model Tiering', agents)
        self.assertIn('Truth-in-System', agents)

    def test_obsolete_patcher_files_removed_and_docs_organized(self):
        for obsolete in (
            'apply_update.py',
            'PACKAGE-INSTRUCTIONS.md',
            'README-SECTION.md',
            'EXAMPLE-QUALITY-REPORT.json',
            'ACCEPTANCE-README.md',
            'docs/v0.3.0-release-notes.md',
        ):
            self.assertFalse((ROOT / obsolete).exists(), obsolete)
        self.assertTrue((ROOT / 'examples/acceptance/README.md').is_file())
        self.assertTrue((ROOT / 'docs/master-prompt.md').is_file())

    def test_standards_grounding_and_field_ux_across_skills(self):
        ui = (ROOT / 'skills/ui-design/SKILL.md').read_text(encoding='utf-8')
        sec = (ROOT / 'skills/security-review/SKILL.md').read_text(encoding='utf-8')
        dep = (ROOT / 'skills/deployment/SKILL.md').read_text(encoding='utf-8')
        sdd = (ROOT / 'skills/system-design/SKILL.md').read_text(encoding='utf-8')
        srs = (ROOT / 'skills/prd-to-srs/SKILL.md').read_text(encoding='utf-8')

        self.assertIn('WCAG 2.2', ui)
        self.assertIn('Form Input Preservation', ui)
        self.assertIn('OWASP MCP Security', sec)
        self.assertIn('Anti-IDOR', sec)
        self.assertIn('One-Gate', dep)
        self.assertIn('IEEE 1016', sdd)
        self.assertIn('IEEE 29148', srs)

    def test_cli_v050_entry_stamp_and_pico_status_bridge(self):
        with tempfile.TemporaryDirectory() as t:
            project = Path(t) / 'app'
            project.mkdir()
            init_run = subprocess.run(
                [sys.executable, str(CLI), 'init', '--project', str(project)],
                capture_output=True, text=True,
            )
            self.assertEqual(init_run.returncode, 0, init_run.stdout + init_run.stderr)
            entry = (project / 'AGENTS.md').read_text(encoding='utf-8')
            self.assertIn('Prezekc Working Model', entry)
            self.assertIn('Three-Tier Authority', entry)

            (project / 'claude').mkdir()
            (project / 'claude' / 'STATUS.md').write_text('# PICO Status\n', encoding='utf-8')
            st_run = subprocess.run(
                [sys.executable, str(CLI), 'status', '--project', str(project)],
                capture_output=True, text=True,
            )
            self.assertEqual(st_run.returncode, 0, st_run.stdout + st_run.stderr)
            self.assertIn('pico-status: claude/STATUS.md', st_run.stdout)


if __name__ == '__main__':
    unittest.main()
