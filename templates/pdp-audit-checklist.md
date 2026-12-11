# Personal Data Protection (UU PDP / PP 33/2026) & Audit Checklist

> Prezekc Working Model v0.6.0 | Technical PDP Readiness & Audit Trail Specification

> **Truth-in-System Notice:** This checklist tracks **technical engineering controls** supporting UU PDP No. 27/2022 and PP No. 33/2026 (effective 2027-01-16). It is not a legal certification or substitute for organizational DPIA/legal review.

## Document Control

| Field | Value |
|---|---|
| Project | [Project Name] |
| Stack / Database | [Framework / DB] |
| Status | `DRAFT` \| `IN_REVIEW` \| `APPROVED` |
| Owner / Data Controller Ref | [Owner] |
| Last Updated | [YYYY-MM-DD] |

## 1. Personal Data (PII) Inventory & Encryption Map

| Table | Column | PII Category (`GENERAL` / `SPECIFIC`) | Encryption (`AES-256-GCM`) | Blind Index (`HMAC-SHA256`) | Retention Period |
|---|---|---|---|---|---|
| `users` | `nik` | `SPECIFIC` | `YES` (`key_version`) | `nik_hash` (`UNIQUE`) | [e.g., 5 years / account lifetime] |
| `users` | `phone` | `GENERAL` | `YES` (`key_version`) | `phone_hash` | [Retention policy] |

## 2. Append-Only Audit Trail (`audit_logs`) Design

- [ ] Dedicated `audit_logs` table with `user_id`, `user_name`/`role`, `action`, `table_name`, `record_id`, `old_values`, `new_values`, `ip_address`, `user_agent`, `created_at` (UTC stored; local timezone rendered in UI).
- [ ] `old_values` and `new_values` redact/mask sensitive PII before persistence.
- [ ] Append-only enforced across UI, API routes, ORM/model hooks, and DB permissions (where supported).
- [ ] Sensitive reads (`READ_SENSITIVE`) and data exports (`EXPORT`) logged without logging noisy static views.

## 3. Consent (`user_consents`) & Data Subject Rights

| Control | Implementation Plan / Endpoint | Verification Status (`PASS`/`FAIL`/`NOT_RUN`/`BLOCKED`) | Evidence |
|---|---|---|---|
| Explicit unchecked opt-in consent (separate from T&C) | | `NOT_RUN` | |
| Consent withdrawal (`CONSENT_REVOKED`) | | `NOT_RUN` | |
| Right of Access & Portability (JSON/CSV export, Anti-IDOR) | | `NOT_RUN` | |
| Right of Rectification (logged to `audit_logs`) | | `NOT_RUN` | |
| Right to Erasure / Anonymization (preserving masked `audit_logs`) | | `NOT_RUN` | |
| Zero plain-text PII in application logs / console errors | | `NOT_RUN` | |
| Encryption keys isolated in `.env`/Keystore (`key_version` ready) | | `NOT_RUN` | |

## 4. Organizational Follow-Ups (Outside Code)

- [ ] DPIA assessment needed (especially if processing Specific PII, AI/ML profiling, or large-scale monitoring).
- [ ] 3×24-hour data subject request & breach notification SOP confirmed by project owner.
