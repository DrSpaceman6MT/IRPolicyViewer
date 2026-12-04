# Reference Policy Archive & Update Tracking (`sources/`)

This folder tracks primary-source payer policy documents used to build and verify `policies/*.md`. **Never store any patient PHI here.**

## Structure
- `manifest.json` — Master index of tracked payer policies, their `source_tier`, `access` mode, canonical URLs, `review_cadence`, SHA-256 checksums, and `update_calendar`.
- `raw/<payer>/` — Cached HTML/PDF snapshots downloaded automatically from publicly accessible payer URLs via `python3 viewer/check_policy_updates.py --fetch`.
- `portal_uploads/` — Drop folder for billing/PA staff to save exported PDFs from portal-gated payers (`independent_health`, `mvp`, `highmark_bcbs_wny`, `cigna`/eviCore, `univera`). Naming convention: `<payer>_<policy_id_or_procedure>_<YYYY-MM-DD>.pdf`.
- `CHANGE_LOG.md` — Append-only audit log of detected policy changes, SHA-256 diffs, and uploaded portal snapshots.

## Tracking & Scheduled Updates
- **Check upcoming review windows & coverage status (offline):**
  ```bash
  python3 viewer/check_policy_updates.py --calendar
  python3 viewer/check_policy_updates.py --status
  ```
- **Fetch public policies & detect changes (network):**
  ```bash
  python3 viewer/check_policy_updates.py --fetch
  ```
- **Automated Monthly Monitor:** `.github/workflows/policy-monitor.yml` runs on the 1st of every month and opens a GitHub Issue whenever a tracked public policy changes.
