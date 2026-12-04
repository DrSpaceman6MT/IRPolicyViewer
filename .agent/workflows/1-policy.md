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

1. **Search Official Payer Policies & Classify Source Tier**: Search official payer medical policies (CMS NCDs, NGS/Wellpoint Federal LCDs/LCAs, Clinical Policy Bulletins, Medical Policies, Centene Clinical Policies, InterQual/MCG utilization guidelines) for the requested Interventional Radiology (IR) procedure, CPT code(s), and each payer in the roster.
   - Classify each payer policy into one of three Source Tiers:
     - `TIER_1_PUBLIC_POLICY`: Verbatim public LCD/LCA, Aetna CPB, UHC Medical Policy, or indexed public Centene/Excellus/Highmark policy. Include the canonical URL in `sources/manifest.json`.
     - `TIER_2_PORTAL_OR_DELEGATED_UM`: Portal-gated or delegated UM criteria (`myIH.com` / Evolent, MVP Availity, Highmark WNY NaviNet, Cigna/eviCore). Explicitly note portal verification is required; do not present guideline approximations as verbatim payer rules without flagging them.
     - `TIER_3_NO_STANDALONE_POLICY`: No standalone policy exists (adjudicated via CMS NCD `20.28` / §1862(a)(1)(A), InterQual/MCG, or self-funded ERISA SPD).
2. **Payer-Specific Guardrails (Mandatory)**:
   - **NGS / Wellpoint Federal Medicare (`ngs_medicare`)**: Always identify as `National Government Services (NGS / Wellpoint Federal, eff. April 1, 2026) — MAC Jurisdiction K (NY) / Jurisdiction 6`. Distinguish **Billing & Coding Articles** from **Response-to-Comments Articles** (e.g., `A58100` is Response to Comments, not a Billing & Coding Article).
   - **Highmark BCBS WNY (`highmark_bcbs_wny`)**: Cite ONLY Highmark Western NY Commercial / NY Medicaid / MA policies (`S-xxx`, `R-xx`, `07.01.xxx`). Never cite out-of-state Highmark affiliates (`HHO-DE` Delaware, `HHO-WV` West Virginia).
   - **Univera / Excellus BCBS (`univera`)**: Use Excellus/Univera `X.01.XX` / `11.01.XX` policy numbering; never attribute non-Excellus numbering (e.g., `Medical 256`) to Univera.
   - **Fidelis Care / Wellcare (`fidelis_wellcare`)**: Separate **Fidelis Care (NY Medicaid / Essential Plan / Ambetter QHP)** (`Centene CP.MP.*` + `eMedNY`) from **Wellcare (Medicare Advantage)** (bound by CMS NCDs and NGS/Wellpoint Federal LCDs). Check the Centene `CP.MP` index (e.g., `CP.MP.146`, `CP.MP.253`) before stating no standalone policy exists.
   - **Cigna (`cigna`)**: Check both Cigna Medical Coverage Policies (e.g., `0256`, `0558`) and delegated **eviCore** clinical guidelines (*PVI*, *CMM*, *RadOnc*).
   - **MagnaCare (`magnacare_ny_ipa`)**: Scope strictly to self-funded ERISA/Taft-Hartley TPA & PPO groups; **NYSHIP Empire Plan** belongs under **UnitedHealthcare (`uhc`)**, not MagnaCare.
   - **Multi-Code Procedures**: Never lump covered and non-covered CPT codes under a single "Covered" headline (e.g., separate MOCA `36473` E/I exclusions from thermal RFA `36475` / EVLA `36478` under Aetna CPB `0050` and UHC).
3. **Use Canonical Header & Section Schema**:
   - Include single-line or clean sub-bulleted header keys: `- **Procedure**:`, `- **Primary CPT Code**:` (or `- **Primary CPT Codes**:`), `- **Common ICD-10-CM Codes**:`, `- **Payer**:`, `- **Official Policy Reference**:`, and `- **Verification Note**:`.
   - Compile structured sections:
     - **(a) Coverage Status**: Covered with criteria vs. Investigational / Experimental / Not Medically Necessary (with line-of-business and per-CPT carve-outs).
     - **(b) Symptom Duration and Severity Scales**
     - **(c) Failed Conservative Therapies and Duration**
     - **(d) Imaging Modalities and Exact Numeric Measurements**
     - **(e) Required Specialist Consults and Exclusions** (keep `### Exclusions` clearly separated from consults)
     - **(f) Landmark RCT and Guideline Citations**
   - Every checklist line must start with `- [ ] **Short Label**: ...` (avoid nested `- [ ]` checkboxes).
4. **Save & Validate Checklists**: Save each structured policy checklist to `policies/<procedure>_<payer>.md` using lowercase `snake_case`, log any new public URLs in `sources/manifest.json`, and run `python3 viewer/validate_policies.py` to confirm zero schema or anti-regression errors. Never accept, ask for, or store any patient PHI.
