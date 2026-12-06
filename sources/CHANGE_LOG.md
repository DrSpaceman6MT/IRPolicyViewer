# Payer Policy Change Log

Automated log of detected reference policy updates (SHA-256 diffs from `sources/manifest.json`) and new portal PDF uploads.

<!-- Entries appended automatically by viewer/check_policy_updates.py -->

## 2026-12-04 17:17 UTC
- **BASELINE ARCHIVED**: `CPB 0016` (aetna) -> `sources/raw/aetna/aetna_cpb_0016.html` (sha256 `e9a3dbfb50`)
- **BASELINE ARCHIVED**: `CPB 0050` (aetna) -> `sources/raw/aetna/aetna_cpb_0050.html` (sha256 `5e3c49c894`)
- **BASELINE ARCHIVED**: `CPB 0079` (aetna) -> `sources/raw/aetna/aetna_cpb_0079.html` (sha256 `c912312066`)
- **BASELINE ARCHIVED**: `CPB 0100` (aetna) -> `sources/raw/aetna/aetna_cpb_0100.html` (sha256 `55087792f9`)
- **BASELINE ARCHIVED**: `CPB 0259` (aetna) -> `sources/raw/aetna/aetna_cpb_0259.html` (sha256 `143ea06953`)
- **BASELINE ARCHIVED**: `CPB 0268` (aetna) -> `sources/raw/aetna/aetna_cpb_0268.html` (sha256 `f5159615eb`)
- **BASELINE ARCHIVED**: `CPB 0304` (aetna) -> `sources/raw/aetna/aetna_cpb_0304.html` (sha256 `34fce03fa3`)
- **BASELINE ARCHIVED**: `CPB 0441` (aetna) -> `sources/raw/aetna/aetna_cpb_0441.html` (sha256 `16ee0aef87`)
- **BASELINE ARCHIVED**: `CPB 0541` (aetna) -> `sources/raw/aetna/aetna_cpb_0541.html` (sha256 `4e2f5f2356`)
- **BASELINE ARCHIVED**: `CPB 0828` (aetna) -> `sources/raw/aetna/aetna_cpb_0828.html` (sha256 `c694f940be`)
- **BASELINE ARCHIVED**: `CPB 0856` (aetna) -> `sources/raw/aetna/aetna_cpb_0856.html` (sha256 `54a0bb967c`)
- **BASELINE ARCHIVED**: `LCD L33569` (ngs_medicare) -> `sources/raw/ngs_medicare/ngs_lcd_l33569.html` (sha256 `bb5346532b`)
- **BASELINE ARCHIVED**: `Article A56178` (ngs_medicare) -> `sources/raw/ngs_medicare/ngs_lca_a56178.html` (sha256 `694f355311`)
- **BASELINE ARCHIVED**: `LCD L33575` (ngs_medicare) -> `sources/raw/ngs_medicare/ngs_lcd_l33575.html` (sha256 `7074de71a9`)
- **BASELINE ARCHIVED**: `Article A52870` (ngs_medicare) -> `sources/raw/ngs_medicare/ngs_lca_a52870.html` (sha256 `56e1c80be1`)
- **BASELINE ARCHIVED**: `LCD L37485` (ngs_medicare) -> `sources/raw/ngs_medicare/ngs_lcd_l37485.html` (sha256 `c47f0b81c5`)
- **BASELINE ARCHIVED**: `Article A58100` (ngs_medicare) -> `sources/raw/ngs_medicare/ngs_lca_a58100.html` (sha256 `701b02c7bc`)

## 2026-12-06 20:42 UTC
- **NEW PORTAL PDF**: `sources/portal_uploads/Cigna_Peripheral_Vascular_Interventions.pdf` (sha256 `989cb8546fef…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/Excellus_BPH_PAE_Policy.pdf` (sha256 `10f2337a9221…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/Excellus_Varicose_Veins_Policy.pdf` (sha256 `1eb8f2092494…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/Fidelis_PCS_Embo_Policy.pdf` (sha256 `28591ae56dff…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/Fidelis_Pain_Inj_Policy.pdf` (sha256 `cff7481e5083…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/Fidelis_RF_Uterine_Ablation_Policy.pdf` (sha256 `199e7f92de1c…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/Fidelis_Venaseal_and_Vein_Disorders_Policy.pdf` (sha256 `ef60b8d44eda…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/Highmark_Ablation_of_Solid_Tumors_Policy.pdf` (sha256 `360b1a50d8ed…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/Highmark_Commercial_Prostate_Policy.pdf` (sha256 `7dd92a5ec98b…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/Highmark_Embolization_for_PCS_Policy.pdf` (sha256 `e0893f0bf4d6…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/Highmark_Kypho_Policy.pdf` (sha256 `ad2242499e69…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/Highmark_Miscellaneous_Procedures_Policy.pdf` (sha256 `0bc9dc11d105…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/IHA_Experimental_Policy.pdf` (sha256 `848a473d4996…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/IHA_PCS_Policy.pdf` (sha256 `2a075e4166a0…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/IHA_Varicose_Veins_Policy.pdf` (sha256 `ce1d2b5b421b…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/Univera_Kypho_Policy.pdf` (sha256 `7feb9a634a31…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/Univera_Liver_TARE_Policy.pdf` (sha256 `44c0b991ffcb…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/Univera_PCS_Policy.pdf` (sha256 `0e8d8bc1a7e7…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/Univera_Thermal_Ablation_for_Tumors_Policy.pdf` (sha256 `cdf94172d3c3…`)
- **NEW PORTAL PDF**: `sources/portal_uploads/Univera_Varicose_Veins_Policy.pdf` (sha256 `58a63ee07020…`)

## 2026-12-06 Portal PDF Primary-Source Audit & Policy Updates
- Verified all 20 portal-gated policy PDFs from `sources/portal_uploads/` against `policies/*.md` and updated effective/revision dates across 24 policy files.
- **Coverage Status Flips**:
  - `policies/pae_highmark_bcbs_wny.md`: Flipped **Investigational → Covered (Medically Necessary)** under Highmark NY Policy `S-275-014` (Effective July 1, 2026; supersedes retired `07.01.055`).
  - `policies/pevd_highmark_bcbs_wny.md`: Flipped **Covered → Experimental / Investigational (Non-Covered)** under Highmark NY Policy `S-172-002` (Effective November 7, 2021).
  - `policies/pevd_independent_health.md`: Flipped **Portal-Unknown → Covered (Medically Necessary)** under Independent Health Policy `M20180518036` (Effective July 1, 2018; Last Revision January 1, 2024).
  - `policies/pevd_fidelis_wellcare.md`: Flipped **Covered → Unproven / Non-Covered** on Fidelis Commercial/Medicaid plans under MCG Care Guideline `A-0567` (*Current Role Remains Uncertain*; Wellcare MA remains governed by CMS NCD `20.28`).
- **Critical Policy Number & Criteria Corrections**:
  - `policies/renal_cryoablation_highmark_bcbs_wny.md`: Corrected policy number from `S-158` to `S-137-006` (Effective October 13, 2025).
  - `policies/barrigel_highmark_bcbs_wny.md`: Updated to `S-275-014` (Effective July 1, 2026) and clarified PEG hydrogel vs. hyaluronic acid (Barrigel®) product nuance.
  - `policies/vertebral_augmentation_highmark_bcbs_wny.md`: Added MCG `A-0226` (29th Ed.) criteria and Highmark MA NY Policy `N-24-005` (`0200T`/`0201T` sacroplasty exclusion).
  - `policies/venous_insufficiency_independent_health.md`: Updated to `M050801572` (Last Reviewed September 1, 2024; CEAP ≥ C3, VCSS ≥ 5, MediSource VenaSeal/MOCA exclusion, MOCA/coil embolization E/I).
  - `policies/gae_independent_health.md`, `policies/hae_independent_health.md`, `policies/frozen_shoulder_embolization_independent_health.md`, `policies/aliya_pef_independent_health.md`: Added `M20150623055` (Last Revision November 1, 2025).
  - `policies/venous_insufficiency_fidelis_wellcare.md`: Added `CP.MP.146` (Rev `09/23`) strict VenaSeal restriction (SSV only, or GSV only with documented lidocaine allergy) and 6-week conservative trial.
  - `policies/ufe_fidelis_wellcare.md`: Clarified Centene `CP.MP.187` covers fibroid RFA only, not transcatheter UFE `37243`.
  - `policies/venous_insufficiency_univera.md`: Updated to `7.01.47` (Effective October 16, 2025) and explicitly flagged MOCA (`36473`/`36474`) and perforator sclerotherapy as investigational.
  - `policies/vertebral_augmentation_univera.md`, `policies/y90_univera.md`, `policies/renal_cryoablation_univera.md`, `policies/pae_univera.md`, `policies/pevd_univera.md`: Verified criteria (including `6.01.17` ≤ 2 levels T5–L5 cap & T1–T4/cervical/sacroplasty E/I; `7.01.69` 3rd TARE not medically necessary) and recorded exact effective dates.
  - `policies/*_cigna.md` (6 files): Aligned with Cigna/eviCore `PVI Guidelines V2.0.2025` (Effective October 1, 2025), including `PVI.201.C`/`PVI.202.C` venous rules, `PVI.204.C` Nutcracker surgical-first rule, `PVI.400.A` 4-pathway PAE criteria, and removal of unsupported post-TKA hemarthrosis claim from `gae_cigna.md`.
