# Interventional Radiology Prior-Authorization Consultation Templates

This workspace is dedicated to researching payer medical policies, building Interventional Radiology (IR) prior-authorization telemedicine consultation templates for **Freed.ai** (Structured Templates), and providing a local policy requirements viewer.

## Workspace Rules

1. **Zero Patient PHI**: Never accept, ask for, or store patient Protected Health Information (PHI).
2. **Strict File Organization**: Keep all generated files strictly inside `policies/`, `templates/`, `viewer/`, and `sources/`.
   - `policies/` — Structured payer medical policy checklists (`<procedure>_<payer>.md`)
   - `templates/` — Copy-paste-ready Freed.ai Structured Templates (`<procedure>_freed.md`)
   - `viewer/` — Local policy requirements viewer (`index.html`, `build_data.py`, `validate_policies.py`, `check_policy_updates.py`, `data.js`)
   - `sources/` — Reference policy archive (`manifest.json`, `raw/`, `portal_uploads/`, `CHANGE_LOG.md`)
3. **Telemedicine Compliance & Primary-Source Citation Integrity**:
   - All clinic consults are conducted via telemedicine: never auto-default hands-on physical exam findings. Use an `Objective` section capturing only video-observed, patient-reported, or reviewed referring-specialist findings (`(If not mentioned, omit this line)`).
   - Never fabricate or extrapolate citations, trial outcomes, CPT/HCPCS codes, or payer policy IDs. Verify PMIDs/DOIs, exact study designs, and official CMS/payer references before finalizing templates.
