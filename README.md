<p align="center">
  <img src="assets/logo-pcs-3d.png" alt="PREZEKC AI logo" width="140">
</p>

<h1 align="center">PREZEKC AI</h1>

<p align="center">
  <b>Structured software engineering for AI coding assistants.</b><br>
  <sub>Working Model: <b>Prezekc v0.5.0</b> (Effective: 2026-12-06) — From requirements and system design to verified code,<br>
  with durable context, fresh-eyes review, standards-grounded skills, and human approval at every gate.</sub>
</p>

<p align="center">
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/Prezekc-v0.5.0-blue.svg?style=for-the-badge&logo=git&logoColor=white" alt="Prezekc v0.5.0"></a>
  <a href="AGENTS.md"><img src="https://img.shields.io/badge/Effective-2026--12--06-2ea44f?style=for-the-badge" alt="Effective 2026-12-06"></a>
  <a href="https://github.com/Hasanah977/prezekc-ai-framework/actions"><img src="https://img.shields.io/github/actions/workflow/status/Hasanah977/prezekc-ai-framework/framework-validation.yml?branch=main&label=framework%20validation&style=for-the-badge&logo=githubactions&logoColor=white" alt="Framework validation workflow status"></a>
  <a href="#6-quick-start"><img src="https://img.shields.io/badge/Python-3.12%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12 or later"></a>
  <a href="#10-license"><img src="https://img.shields.io/badge/License-Not%20selected-lightgrey?style=for-the-badge" alt="License not selected"></a>
</p>

> **The short version.** **Prezekc** (`PREZEKC AI Framework`) is a technology-agnostic engineering working model of rules, 16 modular skills, 16 controlled templates, and 5 zero-dependency Python tools. It is not an AI model or autonomous daemon — your coding assistant executes the work, Prezekc keeps the engineering disciplined, and you own every consequential decision.

<p align="center">
  <b>Jump to:</b>
  <a href="#1-the-prezekc-working-model-v050">Working Model</a> ·
  <a href="#2-the-problem-it-solves">Problem</a> ·
  <a href="#3-engineering-stages-p01p09">Stages</a> ·
  <a href="#4-modern-ai-orchestration--governance">AI Orchestration</a> ·
  <a href="#5-whats-inside">What's inside</a> ·
  <a href="#6-quick-start">Quick start</a> ·
  <a href="#7-import-mode">Import mode</a> ·
  <a href="#9-documentation-and-contributing">Docs</a>
</p>

---

## 1. The Prezekc working model (`v0.5.0`)

- **Working Model Name:** `Prezekc`
- **Active Version:** `v0.5.0`
- **Effective Date:** `2026-12-06`

You state your goal once. Under **Prezekc**, your assistant orients itself from durable project records, loads only the skill required for the current stage, separates specification authoring from stateless **Fresh-Eyes Review**, verifies work with real checks, and presents one recommended next step at each gate. Every substantive response opens with the **Prezekc** model stamp and closes with a concise outcome summary, verification status, version, and effective date.

---

## 2. The problem it solves

| Instead of | Prezekc gives you |
|:---|:---|
| Pasting giant mega-prompts every session | Compact entry-point routing (`AGENTS.md`, `CLAUDE.md`, Cursor, Copilot) + `prezekc.py status` snapshot (`< 1.5 KB`) |
| Jumping straight into vibe-coding | Problem analysis, traceable `PRD → SRS → RTM`, stack justification (`ADR-*`), and a Mermaid system flowchart in `SDD` first |
| Long-chat blind spots & hallucinated "done" | **Elephant–Goldfish** fresh-eyes review + honest `PASS` / `FAIL` / `NOT_RUN` / `BLOCKED` evidence & **Truth-in-System** parity |
| Generic "AI slop" UI & broken forms | Reference-first UI gate, preserved form inputs on error, `>= 48x48px` password/touch ergonomics, human microcopy, & WCAG 2.2 checks |
| Burning flagship quota on trivial checks | **Cognitive Model Tiering** (*Architect / Builder / Fast Verifier*) + **Model Sunset Guard** against retired model IDs |
| Losing context across sessions or agents | Durable `project-context.md`, `decisions.md`, `verification-log.md`, `change-request.md`, + `claude/STATUS.md` PICO bridge |

---

## 3. Engineering stages (`P01–P09`)

```mermaid
flowchart LR
    P01["P01–P03<br/>Understand & Analyze"] --> P04["P04<br/>PRD"]
    P04 -->|Owner Approval| P05["P05<br/>SRS & RTM"]
    P05 -->|Owner Approval| P06["P06<br/>SDD + Flowchart + Tasks"]
    P06 -->|Fresh-Eyes + Approval| P07["P07<br/>Build Increment"]
    P07 --> P08["P08<br/>Verify & Audit"]
    P08 -->|Owner Release Go| P09["P09<br/>Recoverable Release"]
```

| Stage | Deliverable | Assistant Responsibility | Owner Gate |
|:---|:---|:---|:---|
| **`P01–P03` Understand** | System Analysis, Comparative Study, Requirement Analysis | Study existing process, compare real alternatives, extract stakeholder needs | Clarify scope & constraints |
| **`P04` Product (`PRD`)** | `prd.md` (authored or imported) | Define product intent, scope, exclusions, and acceptance outcomes | **Approve PRD** |
| **`P05` System (`SRS` & `RTM`)** | `srs.md`, `rtm.md` (IEEE 29148 / ISO 25010 grounded) | Derive testable system behavior and map every requirement back to PRD | **Approve SRS** |
| **`P06` Design (`SDD` & Plan)** | `system-design.md`, `decisions.md`, `ui-ux-flow.md`, `tasks.md` | Justify language/framework/DB (`ADR-*`), draw Mermaid system flowchart, map UI states, split tasks | **Approve Design** |
| **`P07` Build** | Source code + unit tests | Implement one task at a time (*Smallest Complete Change*), anti-slop UI & field-tested UX | Review increment |
| **`P08` Verify** | `verification-log.md`, security & UI reviews | Run CLI tests, live browser checks (`browser` / `chrome-devtools-mcp`), OWASP security review, fresh-eyes audit | Continue or revise |
| **`P09` Release & Maintain** | Release package, `change-request.md` (`CHG-*`) | Prepare `preflight + code/DB backup + idempotent deploy + rollback`; handle bugfixes via `change-and-debugging` | **Approve Release / `CHG-*`** |

Small bugfixes on existing projects do **not** restart `P01–P06` — the assistant runs `prezekc.py status`, loads [`change-and-debugging`](skills/change-and-debugging/SKILL.md), reproduces the root cause, and verifies a minimal regression fix.

---

## 4. Modern AI orchestration & governance

1. **Three-Tier Operating Boundaries:**
   - **Tier 1 (`Autonomous`):** Read-only inspection, `prezekc.py status/check`, and scoped internal code/test fixes.
   - **Tier 2 (`Baseline-Gated`):** `PRD`, `SRS`, `SDD` (stack + flowchart), and initial UI visual direction require owner review.
   - **Tier 3 (`Hard Stop`):** Production deploy (`PASS != OWNER_APPROVED`), breaking API/schema changes (`CHG-*`), destructive DB/git commands, PII/secret exposure, or unvetted MCP servers require explicit owner authorization.
2. **Cognitive Model Tiering & Anti-Quota-Drain:**
   - **Architect / Deep Tier** (e.g., *Gemini 4 Carbon*, *Claude Opus*, *GPT-5 Pro*): complex `P06` architecture, security/compliance audits, and synthesis.
   - **Builder / Daily Tier** (e.g., *Gemini 4 Neon*, *Claude Sonnet*): daily `P07` coding, cross-file refactoring, and debugging.
   - **Fast / Verifier Tier** (e.g., *Gemini 4 Hydrogen / Flash*): CLI checks, live `browser` UI inspection, and parallel read-only fan-out.
3. **Elephant–Goldfish Verification:** Long-horizon sessions (*Elephant*) hold `project-context.md` and draft artifacts; stateless read-only passes (*Goldfish*) audit specs and release candidates with fresh eyes before owner sign-off.
4. **Standards Grounding & MCP Safety:** Skills align with **IEEE 29148**, **IEEE 1016**, **ISO/IEC 25010**, **WCAG 2.2**, **OWASP ASVS / Top 10 / MCP Security**, and **UU PDP / GDPR** privacy principles without corporate multi-department prompt bloat.

---

## 5. What's inside

| Part | What it is | Where |
|:---|:---|:---|
| **16 skills** | Modular, standards-grounded procedures loaded on demand | [`skills/`](skills/) |
| **6 roles** | Logical responsibilities: Research Analyst, System Analyst, Requirements Engineer, System Architect, Development Engineer, Verification Engineer | [`agents/`](agents/) · [`AGENTS.md`](AGENTS.md) |
| **16 templates** | Controlled formats for PRD, SRS, RTM, SDD (with stack rationale & Mermaid flowchart), continuity records (`project-context`, `decisions`, `verification-log`, `change-request`), and reviews | [`templates/`](templates/) |
| **5 Python tools** | Zero-dependency CLI (`init`, `upgrade`, `status`, `check`), structure validator, requirement extractor, traceability validator, quality report gate | [`tools/`](tools/) |
| **Governance & workflows** | Three-tier authority, handoff protocols, full lifecycle, web, mobile, and brownfield maintenance workflows | [`core/`](core/) · [`workflows/`](workflows/) |

<details>
<summary><b>The 16 skills</b></summary>

<br>

| Area | Skills |
|:---|:---|
| **Discovery and requirements** | [`system-analysis`](skills/system-analysis/SKILL.md) · [`comparative-study`](skills/comparative-study/SKILL.md) · [`requirement-analysis`](skills/requirement-analysis/SKILL.md) · [`prd-generation`](skills/prd-generation/SKILL.md) · [`prd-to-srs`](skills/prd-to-srs/SKILL.md) |
| **Design and planning** | [`system-design`](skills/system-design/SKILL.md) · [`ui-ux-flow`](skills/ui-ux-flow/SKILL.md) · [`ui-design`](skills/ui-design/SKILL.md) · [`task-breakdown`](skills/task-breakdown/SKILL.md) |
| **Development and quality** | [`web-development`](skills/web-development/SKILL.md) · [`mobile-development`](skills/mobile-development/SKILL.md) · [`code-quality`](skills/code-quality/SKILL.md) · [`security-review`](skills/security-review/SKILL.md) · [`testing`](skills/testing/SKILL.md) |
| **Maintenance and delivery** | [`change-and-debugging`](skills/change-and-debugging/SKILL.md) · [`deployment`](skills/deployment/SKILL.md) |

</details>

<details>
<summary><b>The 5 Python tools</b></summary>

<br>

| Tool | What it does |
|:---|:---|
| `tools/prezekc.py` | Project CLI: `init` (`--target` adapters), `upgrade` (non-invasive), `status` (`< 1.5 KB` snapshot + `claude/STATUS.md` awareness), and `check` (unified folded verification) |
| `tools/validate_framework.py` | Checks framework structure, skill frontmatter, and local Markdown links |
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
python tools/prezekc.py init --project "D:\Projects\my-application" --target all
```

(`--target` supports `agents`, `claude`, `cursor`, `copilot`, or `all`. Later updates use `python tools/prezekc.py upgrade --project "D:\Projects\my-application"` without overwriting your project files.)

**3. Start your AI session**

Copy the ready-made Indonesian Master Prompt in [`docs/master-prompt.md`](docs/master-prompt.md), or give your assistant this short starter:

```text
Use the Prezekc v0.5.0 working model in .prezekc/framework.
1. Open with the Prezekc v0.5.0 header and close with a short summary, version (v0.5.0), and effective date (2026-12-06).
2. Run `python .prezekc/framework/tools/prezekc.py status --project .` first.
3. Read AGENTS.md and load only the skill relevant to our active stage.
4. Do not invent approvals, test results, or unbacked compliance claims. Ask for my decision at every baseline gate.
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

- Guarantee bug-free, vulnerability-free, or legally compliant software from documentation alone.
- Authenticate human identity on approval records or run as an autonomous background agent.
- Bundle heavy Node.js/MCP binaries (optional tools like `chrome-devtools-mcp` or `agy-fast` can be used alongside Prezekc when authorized).
- Claim unmeasured token savings or fake benchmark scores.

---

## 9. Documentation and contributing

| Document | Purpose |
|:---|:---|
| [`AGENTS.md`](AGENTS.md) | Prezekc v0.5.0 operating contract, identity stamp, 3-tier boundaries, and model tiering |
| [`FRAMEWORK.md`](FRAMEWORK.md) | Architecture, `P01–P09` lifecycle, traceability, and Elephant–Goldfish verification |
| [`docs/master-prompt.md`](docs/master-prompt.md) | Ready-to-copy Prezekc v0.5.0 Master Prompt (Bahasa Indonesia) |
| [`docs/installation.md`](docs/installation.md) | Setup, multi-assistant targets, status snapshot, check, and non-invasive upgrades |
| [`docs/import-mode.md`](docs/import-mode.md) | Import-first PRD and SRS workflow |
| [`docs/engineering-quality.md`](docs/engineering-quality.md) | Clean architecture, anti-slop UI, and defensive security evidence rules |
| [`workflows/maintenance-and-change.md`](workflows/maintenance-and-change.md) | Brownfield bugfixes, RCA, and `CHG-*` change control |
| [`CHANGELOG.md`](CHANGELOG.md) | Release history (`v0.1.0` – `v0.5.0`) |

---

## 10. License

No open-source license is included yet. Until one is published, all rights stay with the copyright holders, and public visibility alone does not grant permission to redistribute or modify the contents beyond applicable law.

---

<p align="center">
  <img src="assets/logo-pcs-3d.png" alt="PREZEKC" width="56"><br>
  <b>Prezekc Working Model v0.5.0</b> · Effective: 2026-12-06<br>
  <sub>Requirements-driven · Standards-grounded · Fresh-eyes verified · Human-governed</sub>
</p>
