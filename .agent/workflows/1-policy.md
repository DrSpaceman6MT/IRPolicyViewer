---
description: Research official payer medical policies and extract structured prior-authorization criteria for an IR procedure across the default WNY payer roster
---

# 1. Policy Research Workflow

## Default Western NY Payer Roster (10 Payers)

Unless specific payers are requested, automatically research ALL 10 payers below for the requested IR procedure and save one structured checklist per payer using the standardized `<procedure>_<payer>.md` slug:

1. **Highmark BCBS of Western New York** — `policies/<procedure>_highmark_bcbs_wny.md`
2. **UnitedHealthcare (UHC)** — `policies/<procedure>_uhc.md`
3. **Cigna** — `policies/<procedure>_cigna.md`
4. **MVP Health Care** — `policies/<procedure>_mvp.md`
5. **Fidelis Care / Wellcare (Centene)** — `policies/<procedure>_fidelis_wellcare.md`
6. **Independent Health** — `policies/<procedure>_independent_health.md`
7. **Univera Healthcare (Excellus BCBS)** — `policies/<procedure>_univera.md`
8. **Aetna** — `policies/<procedure>_aetna.md`
9. **MagnaCare / NY State IPA** — `policies/<procedure>_magnacare_ny_ipa.md`
10. **NGS / Wellpoint Federal Medicare (MAC Jurisdiction K / 6)** — `policies/<procedure>_ngs_medicare.md` *(CMS contractor rebranded NGS → Wellpoint Federal eff. April 1, 2026; same LCDs/Articles)*

---

## Workflow Steps

1. **Search Official Payer Policies**: Search official payer medical policies (CMS NCDs, NGS LCDs/LCAs, Clinical Policy Bulletins, Medical Policies, Centene Clinical Policies, InterQual/MCG utilization guidelines) for the requested Interventional Radiology (IR) procedure, CPT code(s), and each payer in the roster.
2. **Extract Structured Criteria**: Compile a comprehensive checklist for each payer covering all of the following:
   - **(a) Coverage Status**: Covered with criteria vs. Investigational / Experimental / Not Medically Necessary (plus exact official policy number/title when publicly published, or note if the payer uses MCG/InterQual/plan-specific guidelines or lacks a standalone policy).
   - **(b) Symptom Duration and Severity Scales**: Required duration of symptoms and any mandatory validated scoring/severity scales and thresholds.
   - **(c) Failed Conservative Therapies**: Required prior conservative treatments, medications, or interventions and their minimum required durations.
   - **(d) Imaging Modalities and Measurements**: Required pre-procedural imaging modalities (e.g., `CT`, `MR`, `US`) and exact numeric measurement thresholds or anatomical criteria.
   - **(e) Specialist Consults and Exclusions**: Required specialist evaluations/consultations and absolute or relative exclusion criteria/contraindications.
   - **(f) Evidence and Guidelines**: 2–4 landmark randomized controlled trials (RCTs) or SIR/AUA/ACR/ACOG/society guideline citations supporting the procedure.
3. **Save Checklists**: Save each structured policy checklist to `policies/<procedure>_<payer>.md` using lowercase `snake_case`. Never accept, ask for, or store any patient PHI.
