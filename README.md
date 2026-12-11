<p align="center">
  <img src="assets/logo-pcs-3d.png" alt="PREZEKC AI logo" width="140">
</p>

<h1 align="center">PREZEKC AI</h1>

<p align="center">
  <b>Structured software engineering for AI coding assistants.</b><br>
  <sub>Working Model: <b>Prezekc v0.6.0</b> (Effective: 2026-12-11) — Dual-Track specs (<code>Spec-Fast</code> &amp; <code>Full P01–P09</code>),<br>
  IT governance &amp; risk, on-demand UU PDP &amp; audit trail, user-delight UX, and human approval at every gate.</sub>
</p>

<p align="center">
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/Prezekc-v0.6.0-blue.svg?style=for-the-badge&logo=git&logoColor=white" alt="Prezekc v0.6.0"></a>
  <a href="AGENTS.md"><img src="https://img.shields.io/badge/Effective-2026--12--11-2ea44f?style=for-the-badge" alt="Effective 2026-12-11"></a>
  <a href="https://github.com/Hasanah977/prezekc-ai-framework/actions"><img src="https://img.shields.io/github/actions/workflow/status/Hasanah977/prezekc-ai-framework/framework-validation.yml?branch=main&label=framework%20validation&style=for-the-badge&logo=githubactions&logoColor=white" alt="Framework validation workflow status"></a>
  <a href="#6-quick-start"><img src="https://img.shields.io/badge/Python-3.12%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12 or later"></a>
  <a href="#10-license"><img src="https://img.shields.io/badge/License-Not%20selected-lightgrey?style=for-the-badge" alt="License not selected"></a>
</p>

> **The short version.** **Prezekc** (`PREZEKC AI Framework`) is a technology-agnostic engineering working model of rules, **18 modular skills**, **21 controlled templates**, **5 workflows**, and **5 zero-dependency Python tools**. It is not an AI model or autonomous daemon — your coding assistant executes the work, Prezekc keeps engineering disciplined and user-centered, and you own every consequential decision.

<p align="center">
  <b>Jump to:</b>
  <a href="#1-the-prezekc-working-model-v060">Working Model</a> ·
  <a href="#2-the-problem-it-solves">Problem</a> ·
  <a href="#3-dual-track-engineering-stages">Dual-Track Stages</a> ·
  <a href="#4-modern-ai-governance-pdp--user-delight">Governance, PDP &amp; UX</a> ·
  <a href="#5-whats-inside">What's inside</a> ·
  <a href="#6-quick-start">Quick start</a> ·
  <a href="#7-import-mode">Import mode</a> ·
  <a href="#9-documentation-and-contributing">Docs</a>
</p>

---

## 1. The Prezekc working model (`v0.6.0`)

- **Working Model Name:** `Prezekc`
- **Active Version:** `v0.6.0`
- **Effective Date:** `2026-12-11`

You state your goal once. Under **Prezekc**, your assistant chooses the right workflow depth with you (**`Spec-Fast`** for lean MVPs or **`Full P01–P09`** for enterprise/team/academic systems), clarifies ambiguities before designing (**Clarify Gate**), audits cross-artifact consistency with fresh eyes before coding (**Pre-Code Analyze Gate**), applies on-demand **UU PDP / PP 33/2026 & Audit Trail** controls whenever Personal Data is involved, tracks governance & risk (`RACI`, `TELOS`, `risk-register.md`), and crafts systems users genuinely enjoy using. Every substantive response opens with the **Prezekc** model stamp and closes with a concise outcome summary, verification status, version, and effective date.

---

## 2. The problem it solves

| Instead of | Prezekc v0.6.0 gives you |
|:---|:---|
| One-size-fits-all heavy docs or chaotic vibe-coding | **Dual-Track Workflow:** lean `Spec-Fast` (`constitution → spec → plan → tasks`) OR formal `Full P01–P09` (`PRD → SRS/RTM → SDD`) |
| AI guessing ambiguous requirements & contradicting itself | Explicit **Clarify Gate** before design + **Pre-Code Analyze Gate** (*Elephant–Goldfish Fresh-Eyes Review*) before coding |
| Apps that pass tests but frustrate real users | **5 Laws of User Delight:** 1–3 click primary journeys, perceived performance, Forgiving UX (preserved form inputs), guided empty states, human copy, & UAT usability checks |
| Unprotected PII & missing compliance auditability | On-demand **`pdp-compliance-and-audit`** (UU PDP No. 27/2022 & PP No. 33/2026): AES-256-GCM + Blind Index, UTC append-only `audit_logs`, opt-in `user_consents`, & data subject rights |
| Unmanaged project, security, or adoption risks | **`governance-and-risk`** + `risk-register.md` (RACI ownership, KPI alignment, 5-Whys, As-Is/To-Be, TELOS feasibility, ISO 31000 4T) |
| Losing context across sessions or agents | Compact `< 1.5 KB` `prezekc.py status` snapshot, `project-context.md`, `decisions.md`, & `claude/STATUS.md` PICO bridge |

---

## 3. Dual-track engineering stages

Choose the track proportional to your project — **both tracks enforce Clarify, stack rationale (`ADR-*`), Mermaid system flowcharts, Pre-Code Analyze, and human approval**:

```mermaid
flowchart LR
    Start([New Project]) --> Track{Choose Track}
    Track -->|MVP / Solo| SF["Spec-Fast<br/>constitution.md -> spec.md"]
    Track -->|Team / Thesis / Large| Full["Full P01–P05<br/>Analysis -> PRD -> SRS & RTM"]
    SF --> Clarify["Clarify Gate<br/>(Resolve Ambiguities)"]
    Full --> Clarify
    Clarify -->|Owner Approval| Design["Plan / SDD (P06)<br/>Stack ADR + Mermaid Flowchart + Tasks"]
    Design --> Analyze["Pre-Code Analyze Gate<br/>(Fresh-Eyes Cross-Check)"]
    Analyze -->|Owner Approval| Build["Build (P07)<br/>Smallest Complete Change + User Delight UX"]
    Build --> Verify["Verify (P08)<br/>Tests + Live Browser + Security/PDP + UAT"]
    Verify -->|Owner Release Go| Release["Release & Maintain (P09)<br/>Preflight + Backup + Rollback / CHG-*"]
```

| Track | Best For | Core Artifacts | Workflow Guide |
|:---|:---|:---|:---|
| **`Spec-Fast Mode`** | Solo devs, MVPs, rapid product iterations | `constitution.md`, `spec.md`, `plan.md`, `tasks.md` | [`workflows/spec-fast.md`](workflows/spec-fast.md) |
| **`Full Engineering` (`P01–P09`)** | Teams, enterprise apps, thesis/academic RPL (IEEE 29148/1016) | `system-analysis`, `PRD`, `SRS`, `RTM`, `SDD`, `ui-ux-flow`, `tasks.md`, `risk-register.md` | [`workflows/full-lifecycle.md`](workflows/full-lifecycle.md) |
| **`Brownfield Maintenance`** | Bugfixes & controlled `CHG-*` on existing codebases | `change-request.md`, `decisions.md`, `verification-log.md` | [`workflows/maintenance-and-change.md`](workflows/maintenance-and-change.md) |

---

## 4. Modern AI governance, PDP & user delight

1. **Three-Tier Operating Boundaries:**
   - **Tier 1 (`Autonomous`):** Read-only inspection, `prezekc.py status/check`, and scoped internal code/test fixes.
   - **Tier 2 (`Baseline-Gated`):** `Clarify`, `PRD`/`SRS`/`spec.md`, `SDD`/`plan.md` (+ `Pre-Code Analyze`), `risk-register.md`, and new UI visual direction require owner review.
   - **Tier 3 (`Hard Stop`):** Production deploy (`PASS != OWNER_APPROVED`), breaking API/schema changes (`CHG-*`), destructive DB/git commands, PII/secret exposure, or unvetted MCP servers require explicit owner authorization.
2. **Cognitive Model Tiering & Anti-Quota-Drain:**
   - **Architect / Deep Tier** (e.g., *Gemini 4 Carbon*, *Claude Opus*, *GPT-5 Pro*): architecture (`P06`/`plan.md`), governance/risk, PDP/security audits, and synthesis.
   - **Builder / Daily Tier** (e.g., *Gemini 4 Neon*, *Claude Sonnet*): daily `P07` coding, cross-file refactoring, and debugging.
   - **Fast / Verifier Tier** (e.g., *Gemini 4 Hydrogen / Flash*): CLI checks, live `browser` UI inspection, and parallel read-only fan-out.
3. **On-Demand UU PDP (UU No. 27/2022 & PP No. 33/2026) & Audit Trail:**
   - Activated only when Personal Data (PII) is handled: **AES-256-GCM** encryption (`key_version`, keys isolated in `.env`/Keystore) + **HMAC-SHA256 Blind Indexes**, **UTC append-only `audit_logs`** (PII masked), explicit unchecked opt-in **`user_consents`**, and data subject rights (access/export, rectification, erasure/anonymization). Technical controls never masquerade as legal certification (*Truth-in-System*).
4. **IT Governance, Risk & User Delight:**
   - RACI decision ownership, KPI alignment, 5-Whys / As-Is vs To-Be / TELOS feasibility, ISO 31000 4T `risk-register.md`, plus the 5 operational laws of systems users love to use (1–3 click flows, perceived performance, Forgiving UX, guided empty states & human copy, and UAT usability checks).

---

## 5. What's inside

| Part | What it is | Where |
|:---|:---|:---|
| **18 skills** | Modular, standards-grounded procedures loaded on demand | [`skills/`](skills/) |
| **6 roles** | Logical responsibilities: Research Analyst, System Analyst, Requirements Engineer, System Architect, Development Engineer, Verification Engineer | [`agents/`](agents/) · [`AGENTS.md`](AGENTS.md) |
| **21 templates** | Controlled formats for Dual-Track specs (`constitution`, `spec`, `plan`, `PRD`, `SRS`, `RTM`, `SDD`), continuity (`project-context`, `decisions`, `verification-log`, `change-request`), governance/PDP (`risk-register`, `pdp-audit-checklist`), and reviews | [`templates/`](templates/) |
| **5 workflows** | `full-lifecycle`, `spec-fast`, `web-application`, `mobile-application`, and `maintenance-and-change` | [`workflows/`](workflows/) |
| **5 Python tools** | Zero-dependency CLI (`init --mode`, `upgrade`, `status`, `check`), structure validator, requirement extractor, traceability validator, quality report gate | [`tools/`](tools/) |

<details>
<summary><b>The 18 skills</b></summary>

<br>

| Area | Skills |
|:---|:---|
| **Discovery, governance & requirements** | [`system-analysis`](skills/system-analysis/SKILL.md) · [`governance-and-risk`](skills/governance-and-risk/SKILL.md) · [`comparative-study`](skills/comparative-study/SKILL.md) · [`requirement-analysis`](skills/requirement-analysis/SKILL.md) · [`prd-generation`](skills/prd-generation/SKILL.md) · [`prd-to-srs`](skills/prd-to-srs/SKILL.md) |
| **Design, UX & planning** | [`system-design`](skills/system-design/SKILL.md) · [`ui-ux-flow`](skills/ui-ux-flow/SKILL.md) · [`ui-design`](skills/ui-design/SKILL.md) · [`task-breakdown`](skills/task-breakdown/SKILL.md) |
| **Development, security, PDP & testing** | [`web-development`](skills/web-development/SKILL.md) · [`mobile-development`](skills/mobile-development/SKILL.md) · [`code-quality`](skills/code-quality/SKILL.md) · [`pdp-compliance-and-audit`](skills/pdp-compliance-and-audit/SKILL.md) · [`security-review`](skills/security-review/SKILL.md) · [`testing`](skills/testing/SKILL.md) |
| **Maintenance and delivery** | [`change-and-debugging`](skills/change-and-debugging/SKILL.md) · [`deployment`](skills/deployment/SKILL.md) |

</details>

<details>
<summary><b>The 5 Python tools</b></summary>

<br>

| Tool | What it does |
|:---|:---|
| `tools/prezekc.py` | Project CLI: `init` (`--target` adapters + `--mode full\|spec-fast`), `upgrade` (non-invasive), `status` (`< 1.5 KB` Dual-Track snapshot + `claude/STATUS.md` awareness), and `check` (unified folded verification) |
| `tools/validate_framework.py` | Checks framework structure, skill frontmatter (all 18 skills & strict templates), and local Markdown links |
| `tools/extract_requirements.py` | Turns supported PRD, SRS, and RTM Markdown into JSON |
| `tools/validate_requirements.py` | Checks requirement IDs, baselines, and traceability |
| `tools/quality_gate.py` | Checks structure and honest evidence rules of quality reports |

</details>

---

## 6. Quick start

**1. Clone and verify the framework**

```powershell
git clone https://github.com/Hasanah977/prezekc-ai-framework.git
cd prezekc-ai-framework
python tools/prezekc.py check --strict
```

**2. Install Prezekc into your application project**

```powershell
# Full P01–P09 track (default)
python tools/prezekc.py init --project "D:\Projects\my-application" --target all

# Or Spec-Fast track (scaffolds constitution.md for lean MVP flow)
python tools/prezekc.py init --project "D:\Projects\my-application" --mode spec-fast --target all
```

Later updates use `python tools/prezekc.py upgrade --project "D:\Projects\my-application"` without overwriting your custom entry files or project artifacts.

**3. Start your AI session**

Copy the ready-made Indonesian Master Prompt in [`docs/master-prompt.md`](docs/master-prompt.md), or give your assistant this short starter:

```text
Use the Prezekc v0.6.0 working model in .prezekc/framework.
1. Open with the Prezekc v0.6.0 header and close with a short summary, version (v0.6.0), and effective date (2026-12-11).
2. Run `python .prezekc/framework/tools/prezekc.py status --project .` first.
3. Ask whether we are using Spec-Fast or Full Engineering (P01–P09), or Brownfield maintenance.
4. Enforce Clarify Gate before design, Pre-Code Analyze Gate before coding, and activate pdp-compliance-and-audit if Personal Data (PII) is handled.
```

---

## 7. Import mode

Write long PRD or SRS drafts in Google Docs or any external AI editor to save session tokens, then validate them locally:

```powershell
python tools/extract_requirements.py `
  --prd examples/markdown/prd.md `
  --srs examples/markdown/srs.md `
  --rtm examples/markdown/rtm.md `
  --output build/requirements

python tools/validate_requirements.py `
  --prd build/requirements/prd.json `
  --srs build/requirements/srs.json `
  --rtm build/requirements/rtm.json `
  --strict
```

Structural validation checks IDs and links, never requirement correctness or human approval. See the [Import Mode guide](docs/import-mode.md).

---

## 8. What Prezekc will not do

- Guarantee bug-free, vulnerability-free, or legally certified UU PDP compliance from technical templates alone.
- Authenticate human identity on approval records or run as an autonomous background daemon.
- Bundle heavy Node.js/MCP binaries (optional tools like `chrome-devtools-mcp` or `agy-fast` can be used alongside Prezekc when authorized).
- Claim unmeasured token savings or fake benchmark scores.

---

## 9. Documentation and contributing

| Document | Purpose |
|:---|:---|
| [`AGENTS.md`](AGENTS.md) | Prezekc v0.6.0 operating contract, identity stamp, 3-tier boundaries, Dual-Track gates, & model tiering |
| [`FRAMEWORK.md`](FRAMEWORK.md) | Architecture, Dual-Track lifecycle, traceability, PDP/risk governance, & Elephant–Goldfish review |
| [`docs/master-prompt.md`](docs/master-prompt.md) | Ready-to-copy Prezekc v0.6.0 Master Prompt (Bahasa Indonesia) |
| [`workflows/spec-fast.md`](workflows/spec-fast.md) | Lightweight `constitution → spec → clarify → plan → tasks → analyze → implement` guide |
| [`workflows/maintenance-and-change.md`](workflows/maintenance-and-change.md) | Brownfield bugfixes, RCA, and `CHG-*` change control |
| [`docs/installation.md`](docs/installation.md) | Setup (`--mode` & `--target`), status snapshot, unified check, and non-invasive upgrades |
| [`docs/import-mode.md`](docs/import-mode.md) | Import-first PRD and SRS workflow |
| [`docs/engineering-quality.md`](docs/engineering-quality.md) | Clean architecture, anti-slop UI, and defensive security evidence rules |
| [`CHANGELOG.md`](CHANGELOG.md) | Release history (`v0.1.0` – `v0.6.0`) |

---

## 10. License

No open-source license is included yet. Until one is published, all rights stay with the copyright holders, and public visibility alone does not grant permission to redistribute or modify the contents beyond applicable law.

---

<p align="center">
  <img src="assets/logo-pcs-3d.png" alt="PREZEKC" width="56"><br>
  <b>Prezekc Working Model v0.6.0</b> · Effective: 2026-12-11<br>
  <sub>Dual-Track Specs · Governed &amp; Risk-Aware · PDP-Ready · User-Delight UX · Human-Controlled</sub>
</p>
