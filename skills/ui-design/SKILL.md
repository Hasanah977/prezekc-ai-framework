---
name: ui-design
description: >
  Design and review visual UI quality, anti-AI-slop styling, field-tested UX
  ergonomics, human microcopy, and WCAG 2.2 accessibility for web and mobile
  applications while preserving approved UI/UX flows and user design references.
version: 0.3.0
updated: 0.5.0
category: system-design
---

# UI Design, Anti-Slop Aesthetics & Field-Tested UX Quality

## Purpose

Create and review purposeful, accessible, human-centered interfaces **without overriding approved visual references, generating generic "AI slop", or inventing features**. This skill consolidates visual direction, interaction ergonomics, microcopy, and heuristic/WCAG review in coordination with [`ui-ux-flow`](../ui-ux-flow/SKILL.md).

**Standards Grounding:** WCAG 2.2 (AA contrast, focus, target size), Nielsen Usability Heuristics, and platform-native HIG / Material guidelines where applicable.

## Activate When

- The task creates or modifies screens, layouts, styles, forms, components, microcopy, or responsive polish.
- Generic, repetitive AI-generated UI ("AI slop") must be refined into a coherent visual hierarchy.
- The user provides (or needs to establish) a screenshot, Figma mockup, or brand token system.

Do not activate for backend-only work.

## Pre-Implementation Reference Gate (Mandatory)

1. **Check approved UI references first:** If the project has no approved UI design or reference yet, ask the owner before coding UI: whether they have a screenshot/Figma/example to follow, or want **one** tailored design recommendation.
2. **When a reference image is provided:** Inspect layout, color tokens, typography, spacing, and components; summarize observed structure vs unseen states without guessing; keep visual fidelity while adapting responsively.
3. **Anti-AI-Slop Discipline:** Avoid unrequested neon/purple gradients, decorative clutter, inconsistent border radii, placeholder *"Lorem ipsum"* copy, or generic dashboard cards unrelated to domain data.

## Field-Tested UX, User Delight & Microcopy Checklist

1. **Zero-Friction & Minimum Clicks:** Ensure primary daily actions take **1–3 clicks**, leverage smart defaults and auto-fill, and hide advanced controls behind clean progressive disclosure.
2. **Form Input Preservation & Forgiving UX:** Never clear user-entered form values (email, ID numbers, long inputs) on failed login or validation errors. Provide polite inline validation explaining *how to fix the issue*, double-submit button guards, and confirmation/Undo paths for consequential actions.
3. **Credential & Document Ergonomics:** Provide a clear *Show/Hide Password* toggle with comfortable hit area (`>= 48x48px` on touch targets), self-service password update where relevant, and **reuse already uploaded profile documents/assets** rather than forcing repetitive re-uploads.
4. **Guided Empty States & Human Microcopy (`ux-copy`):** Never show blank empty screens — guide users with a friendly explanation and primary CTA (*"Belum ada data — klik + Tambah untuk mulai"*). Write concise, actionable labels and never expose raw technical jargon (`NULL`, `FK constraint`, `422`, stack traces) or *"Lorem ipsum"*.
5. **Perceived Performance & Reactive Updates:** Cover `default`, `loading` (skeleton/progress), `empty`, `error`, `success` (clear toast/feedback), `disabled`, and `confirmation` states; refresh visible state automatically after mutations without requiring manual browser reload (`F5`).
6. **Accessibility & Live Verification:** Check semantic landmarks, keyboard focus order, contrast, text scaling, and viewport responsiveness. Verify in a live browser (`browser` subagent or authorized `chrome-devtools-mcp`) or emulator when available; otherwise record visual/runtime checks honestly as `NOT_RUN`.
7. **Truth-in-UI:** Never render compliance badges, verified seals, or live status indicators for features that are not yet implemented and verified.

## Output

Use [`templates/ui-design-review.md`](../../templates/ui-design-review.md). Record references, component states, ergonomics/microcopy checks, viewport/WCAG evidence, and owner decisions.
