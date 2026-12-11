"""Prezekc Working Model v0.6.0 Dual-Track, UU PDP/Audit, Governance/Risk & User Delight tests."""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / 'tools' / 'prezekc.py'


class V060FeatureTests(unittest.TestCase):
    def test_prezekc_v060_contract_and_readme(self):
        agents = (ROOT / 'AGENTS.md').read_text(encoding='utf-8')
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        self.assertIn('Prezekc Working Model v0.6.0', agents)
        self.assertIn('2026-12-11', agents)
        self.assertIn('PREZEKC-V060-EXTENSION', agents)
        self.assertIn('Clarify Gate', agents)
        self.assertIn('Pre-Code Analyze Gate', agents)
        self.assertIn('Prezekc-v0.6.0', readme)
        self.assertIn('18 skills', readme)

    def test_spec_fast_templates_and_workflow_exist(self):
        for rel in (
            'templates/constitution.md',
            'templates/spec.md',
            'templates/plan.md',
            'workflows/spec-fast.md',
        ):
            self.assertTrue((ROOT / rel).is_file(), rel)
        plan = (ROOT / 'templates/plan.md').read_text(encoding='utf-8')
        self.assertIn('```mermaid', plan)
        self.assertIn('Pre-Code Analyze Gate', plan)

    def test_pdp_and_governance_risk_skills_and_templates(self):
        pdp_skill = (ROOT / 'skills/pdp-compliance-and-audit/SKILL.md').read_text(encoding='utf-8')
        gov_skill = (ROOT / 'skills/governance-and-risk/SKILL.md').read_text(encoding='utf-8')
        self.assertTrue((ROOT / 'templates/pdp-audit-checklist.md').is_file())
        self.assertTrue((ROOT / 'templates/risk-register.md').is_file())

        self.assertIn('name: pdp-compliance-and-audit', pdp_skill)
        self.assertIn('PP No. 33 Tahun 2026', pdp_skill)
        self.assertIn('AES-256-GCM', pdp_skill)
        self.assertIn('Blind Index', pdp_skill)
        self.assertIn('audit_logs', pdp_skill)
        self.assertIn('user_consents', pdp_skill)

        self.assertIn('name: governance-and-risk', gov_skill)
        self.assertIn('ISO 31000', gov_skill)
        self.assertIn('RACI', gov_skill)
        self.assertIn('TELOS', gov_skill)

    def test_user_delight_and_deep_analysis_enhancements(self):
        sa = (ROOT / 'skills/system-analysis/SKILL.md').read_text(encoding='utf-8')
        ux = (ROOT / 'skills/ui-ux-flow/SKILL.md').read_text(encoding='utf-8')
        ui = (ROOT / 'skills/ui-design/SKILL.md').read_text(encoding='utf-8')
        tst = (ROOT / 'skills/testing/SKILL.md').read_text(encoding='utf-8')
        self.assertIn('TELOS', sa)
        self.assertIn('5-Whys', sa)
        self.assertIn('1–3 clicks', ux)
        self.assertIn('Forgiving UX', ux)
        self.assertIn('Zero-Friction', ui)
        self.assertIn('Guided Empty States', ui)
        self.assertIn('Usability & User Satisfaction', tst)

    def test_cli_init_spec_fast_mode_and_status_detection(self):
        with tempfile.TemporaryDirectory() as t:
            project = Path(t) / 'mvp'
            project.mkdir()
            init_run = subprocess.run(
                [sys.executable, str(CLI), 'init', '--project', str(project), '--mode', 'spec-fast'],
                capture_output=True, text=True,
            )
            self.assertEqual(init_run.returncode, 0, init_run.stdout + init_run.stderr)
            self.assertTrue((project / 'constitution.md').is_file())
            self.assertIn('Prezekc Working Model v0.6.0', (project / 'AGENTS.md').read_text(encoding='utf-8'))

            (project / 'spec.md').write_text('# Spec\n| Status | APPROVED |\n', encoding='utf-8')
            (project / 'risk-register.md').write_text('# Risk\n| Status | ACTIVE |\n', encoding='utf-8')
            st_run = subprocess.run(
                [sys.executable, str(CLI), 'status', '--project', str(project)],
                capture_output=True, text=True,
            )
            self.assertEqual(st_run.returncode, 0, st_run.stdout + st_run.stderr)
            self.assertIn('track: spec-fast', st_run.stdout)
            self.assertIn('constitution: constitution.md', st_run.stdout)
            self.assertIn('spec: spec.md [APPROVED]', st_run.stdout)
            self.assertIn('risk-register: risk-register.md [ACTIVE]', st_run.stdout)


if __name__ == '__main__':
    unittest.main()
