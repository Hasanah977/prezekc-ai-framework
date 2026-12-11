---
name: pdp-compliance-and-audit
description: >
  Design and implement technical personal data protection controls aligned with
  UU PDP No. 27/2022 and PP No. 33/2026 (effective 2027-01-16) plus append-only
  audit trails: AES-256-GCM field encryption with blind indexes, UTC audit_logs,
  explicit opt-in consent management, and data subject rights (access, export,
  correction, erasure/anonymization). Activate on demand only when a project
  processes personal data (PII).
version: 0.6.0
category: security-and-compliance
---

# Personal Data Protection (UU PDP / PP 33/2026) & Audit Trail Engineering

## Purpose

Provide concrete, stack-agnostic engineering patterns for **technical personal data protection controls** and **append-only activity auditing** supporting **UU No. 27 Tahun 2022 (UU PDP)** and **PP No. 33 Tahun 2026** (enacted 16 July 2026; effective 16 January 2027).

> **Truth-in-System Boundary:** Implementing these technical controls strengthens compliance readiness, but does **not** constitute legal certification, DPIA completion, or organizational legal sign-off. Never display *"Certified UU PDP Compliant"* badges in UI or generated documents.

## Activate When (Conditional / On-Demand)

Activate this skill **only** when `PRD`, `SRS`, or `spec.md` indicates the application collects, stores, or processes **Personal Data (PII)** — general (e.g., full name, phone, email, address) or specific (e.g., NIK, health records, biometrics, financial/child data).

Do **not** force `audit_logs`, `user_consents`, or field encryption onto static sites, offline calculators, or non-PII utilities.

## Architecture & Implementation Standards

### 1. Application-Level Field Encryption (`AES-256-GCM` + Blind Index)

- **Authenticated Encryption:** Encrypt sensitive PII columns before writing to storage (*encrypt on write*) and decrypt on authorized read (*decrypt on read*) using **AES-256-GCM** (unique random nonce/IV per encryption; never ECB or unauthenticated CBC).
- **Key Isolation & Rotation:** Load encryption keys exclusively from environment variables / secret stores (`.env`, KMS, platform Keystore). Never hardcode keys in source code or store keys inside the database. Include a `key_version` marker so future key rotation works without breaking existing rows.
- **Searchable / Unique Columns (*Blind Index*):** Because randomized AES-256-GCM ciphertexts cannot be queried with `WHERE col = ?` or `UNIQUE`, store a deterministic **HMAC-SHA256 blind index** (using a separate pepper/key from `.env`) in a companion indexed column (e.g., `nik_hash`, `email_hash`) for exact lookups and uniqueness checks.
- **Zero Plain-Text PII in Logs:** Scrub or mask PII from application logs, stack traces, browser console output, and crash telemetry.

### 2. Append-Only Audit Trail (`audit_logs`)

- Maintain a dedicated `audit_logs` table (or vetted framework audit module) recording security-relevant events: `CREATE`, `UPDATE`, `DELETE`, `READ_SENSITIVE`, `EXPORT`, `CONSENT_GIVEN`, `CONSENT_REVOKED`, `LOGIN`, and `LOGOUT`.
- Scope `READ_SENSITIVE` logging to sensitive PII views/downloads/exports rather than every public static page view to avoid unbounded table growth.
- Required columns:
  - `user_id`, `user_name` (or anonymized actor ref), `role`
  - `action`, `table_name`, `record_id`
  - `old_values`, `new_values` (JSON diff with sensitive fields masked/redacted — never raw plain-text PII)
  - `ip_address`, `user_agent`
  - `created_at` (**store in UTC** in the database; format to local timezone such as WIB/WITA/WIT in UI and reports)
- **Strict Append-Only Enforcement:** Provide no edit or delete UI/endpoints for `audit_logs`, and block `UPDATE`/`DELETE` at the ORM/model and database privilege layers where supported.

### 3. Explicit Consent & Data Subject Rights (`user_consents`)

- **Unbundled Opt-In Consent:** Present an explicit, **unchecked-by-default** consent checkbox separate from general Terms & Conditions, stating processing purpose and retention period. Persist consent version, purpose, actor, timestamp (UTC), and revocation state in `user_consents`.
- **Rights Support (aligned with 3×24-hour response readiness):**
  - **Access & Portability:** Authenticated endpoint allowing the subject to view and export their own personal data (JSON/CSV) with Anti-IDOR checks and `EXPORT` audit logging.
  - **Rectification:** Profile/record update flow that logs `UPDATE` changes without exposing raw sensitive values in `audit_logs`.
  - **Erasure (*Right to be Forgotten*) vs Audit Integrity:** Delete or irreversibly anonymize personal data in primary tables (and delete associated private uploads) when requested or when retention expires. Because `audit_logs` stores masked/pseudonymized entries rather than raw PII, audit integrity remains intact after erasure.
- **Incident Readiness:** Document data breach escalation paths (supporting 3×24-hour notification workflows) and DPIA trigger notes when using AI/ML/IoT on personal data.

## Procedure

1. Classify PII fields (General vs Specific) and record them in `templates/pdp-audit-checklist.md`.
2. Design database migrations for encrypted columns + blind indexes, `audit_logs`, and `user_consents` in `SDD` / `plan.md`.
3. Implement reusable encryption/blind-index helpers and automatic audit middleware/hooks/traits idiomatic to the approved stack.
4. Implement explicit opt-in consent, subject-rights endpoints (with Anti-IDOR), and an authorized read-only audit history view.
5. Verify with automated tests: ciphertext stored in DB (not plain text), blind-index lookup works, `audit_logs` rejects mutation, PII is masked in logs, and erasure anonymizes primary records cleanly.

## Output

Use [`templates/pdp-audit-checklist.md`](../../templates/pdp-audit-checklist.md) and coordinate verification with [`security-review`](../security-review/SKILL.md).
