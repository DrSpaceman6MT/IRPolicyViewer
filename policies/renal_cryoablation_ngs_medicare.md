# Prior-Authorization Policy Checklist: Percutaneous Renal Tumor Cryoablation — NGS Medicare (MAC Jurisdiction K / 6)

- **Procedure**: Percutaneous Renal Tumor Cryoablation (Image-Guided Renal Cryotherapy)
- **Primary CPT Code**: `50593` — *Ablation, renal tumor(s), unilateral, percutaneous, cryotherapy*
  - **Laterality & Medicare MPFS / OPPS Bundling Nuances**: `50593` is defined as **unilateral** (covering one or more tumors in one kidney per session). For same-session bilateral renal cryoablation under Medicare, append **Modifier `50`** on a **single claim line with 1 unit of service** (`50593-50`, 1 unit — do NOT split into separate `RT`/`LT` lines; verify current CMS MPFS bilateral surgery indicator). Per the AMA CPT parenthetical under `50593`, **imaging guidance and ablation monitoring are NOT bundled into `50593`** and are separately reportable: `77013` (*CT guidance/monitoring for parenchymal tissue ablation* — standard), `77022` (*MR guidance/monitoring*), or `76940` (*US guidance/monitoring*; append `-26` for professional component in hospital/ASC facility settings; verify quarterly CMS NCCI PTP edits). Under Hospital OPPS, `50593` maps to a designated surgical/percutaneous APC (consumable cryoprobes/gases are packaged at the facility level and not separately billed by physicians).
- **Related / Alternate CPT Codes**: `50200` (*Renal biopsy; percutaneous, by trocar or needle* — reportable with `RT`/`LT` and `-59`/`-XU` when performed prior to or concurrently with `50593` subject to CMS NCCI edits; MUE = 1); `50592` (*percutaneous RFA*); `50542` (*laparoscopic renal mass ablation*); `50250` (*open cryosurgical renal mass ablation*)
- **Common ICD-10-CM Codes**: `C64.1` / `C64.2` (Malignant neoplasm of right/left kidney, except renal pelvis — primary covered diagnosis), `D41.01` / `D41.02` (Neoplasm of uncertain behavior of right/left kidney — indeterminate solid enhancing renal mass pre-biopsy), `D30.01` / `D30.02` (Benign neoplasm of right/left kidney — audit risk unless documented indeterminate prior to concurrent biopsy/ablation); supporting codes: `Z90.5` (Solitary kidney), `N18.3`–`N18.5` (CKD Stages 3–5), `Q85.83` (Von Hippel-Lindau syndrome)
- **Payer**: Original Medicare — National Government Services (NGS / Wellpoint Federal, eff. April 1, 2026), Medicare Administrative Contractor (MAC) Jurisdiction K (New York, New England) and Jurisdiction 6
- **Official Policy Reference**: **No CMS National Coverage Determination (NCD)** and **no standalone active NGS Jurisdiction K Local Coverage Determination (LCD) or Local Coverage Article (LCA) restricting CPT `50593`**; governed by **Social Security Act §1862(a)(1)(A) ("reasonable and necessary")**, **NCCN Clinical Practice Guidelines in Oncology (Kidney Cancer)**, and **AUA Renal Mass Guidelines**.
- **Verification Note**: Original Medicare does **not** require prior authorization for outpatient `50593` (not on the CMS Hospital Outpatient Prior Authorization list), **however**, claims are subject to post-payment RAC/MAC medical-necessity audit. Always check the **CMS Medicare Coverage Database (MCD)** for any newly issued NGS LCD/LCA before service. Never include patient PHI in template files.

---

## (a) Coverage Status

- **Status**: **Covered (Reasonable and Necessary under Original Medicare)** for localized cT1a renal cell carcinoma (RCC) **≤ 4.0 cm** (strongest guideline support **≤ 3.0 cm**) without pre-service prior authorization, provided medical-record documentation clearly substantiates Medicare reasonable-and-necessary criteria.
- **Size & Clinical Subgroup Distinctions**:
  - **Localized cT1a ≤ 3.0 cm (Optimal AUA/NCCN Tier) & 3.1–4.0 cm (Standard MAC Benchmark ≤ 4.0 cm)**: **Covered / Reasonable and Necessary** for suspected or biopsy-proven localized RCC **≤ 4.0 cm** when documentation supports **any** of the following:
    1. **Poor / High-Risk Surgical Candidate**: Advanced age, frailty, or comorbid medical conditions elevating perioperative morbidity/mortality of partial or radical nephrectomy.
    2. **Imperative Nephron-Sparing Indication**: **Solitary kidney**, **pre-existing CKD / impaired renal function (eGFR < 60 mL/min/1.73m²)**, **bilateral/multifocal renal tumors**, or **hereditary RCC syndromes** (e.g., VHL, HPRC, BHD).
    3. **Informed Patient Selection (≤ 3.0 cm)**: Under Original Medicare (incorporating AUA 2021 and NCCN Category 2A guidance), percutaneous cryoablation is also reasonable and necessary for cT1a masses **≤ 3.0 cm** when a patient elects percutaneous thermal ablation after thorough urology counseling on partial nephrectomy and active surveillance.
  - **cT1b Renal Masses (> 4.0 cm)**: **Case-by-Case Medical Necessity (Higher Audit Scrutiny)**. Must clearly document why surgical resection is contraindicated (medically inoperable, solitary kidney salvage, or palliative local control), multidisciplinary tumor board endorsement, and acceptance of elevated local recurrence/retreatment risk per NCCN/SIR guidelines.
  - **Benign Renal Masses (Angiomyolipoma / Oncocytoma)**: Routine ablation of asymptomatic benign macroscopic fat-containing **angiomyolipoma (AML)** is generally **not considered reasonable and necessary** (managed via surveillance or arterial embolization if ≥ 4.0 cm or bleeding). If an indeterminate enhancing solid renal mass (`D41.01`/`D41.02`) undergoes concurrent biopsy + cryoablation and pathology subsequently returns benign **oncocytoma**, clearly document pre-ablation radiologic inability to exclude RCC so the record withstands MAC/RAC audit.
  - **Medicare Advantage Implication**: All Western NY Medicare Advantage plans (Highmark MA, UHC MA, Wellcare, Univera MA, Independent Health MA, Aetna MA, MVP MA) are legally obligated under 42 CFR §422.101 to cover Original Medicare benefits for `50593`, though MA plans may impose prior authorization.

---

## (b) Clinical Stage and Patient Selection Criteria

- [ ] **Clinical Stage**: Localized **cT1aN0M0** solid enhancing renal mass (biopsy-proven or radiologically suspected RCC without regional nodal or distant metastatic disease).
- [ ] **Exact Tumor Diameter**: Maximum diameter **≤ 4.0 cm** (explicitly highlight **≤ 3.0 cm** whenever met per AUA/NCCN optimal thermal ablation criteria).
- [ ] **Patient Selection Qualifiers (Document Clearly for Audit Readiness)**:
  - [ ] **Surgical Risk / Comorbidities**: Document **ASA Physical Status Class** (ASA III–IV), **ECOG Performance Status**, **Charlson Comorbidity Index**, advanced age/frailty, and specific operative risks (cardiopulmonary disease, anticoagulation/DAPT, cirrhosis, morbid obesity, hostile abdomen/prior surgeries).
  - [ ] **Imperative Nephron-Sparing Indications**:
    - [ ] **Solitary kidney** (`Z90.5`) or non-functioning contralateral kidney
    - [ ] **Pre-existing CKD / renal insufficiency** (**eGFR < 60 mL/min/1.73m²**, CKD Stage 3–5)
    - [ ] **Bilateral synchronous or metachronous renal tumors**
    - [ ] **Hereditary RCC syndrome** (VHL, BHD, HPRC, tuberous sclerosis)
  - [ ] **Informed Patient Preference**: Documented urology + IR counseling comparing oncologic outcomes, local recurrence/retreatment rate, and lower procedural morbidity of percutaneous cryoablation vs. partial nephrectomy and active surveillance.

---

## (c) Surgical Alternatives Considered and Conservative / Surveillance Context

- [ ] **Partial Nephrectomy (Reference Standard)**: Document urology evaluation of robotic, laparoscopic, or open partial nephrectomy and explicitly explain why percutaneous cryoablation is medically preferred (surgical risk, nephron preservation, or informed preference after multidisciplinary counseling for ≤ 3.0 cm masses).
- [ ] **Radical Nephrectomy**: Document why radical nephrectomy is inappropriate due to unacceptable loss of functional renal parenchyma.
- [ ] **Active Surveillance (AS)**: Explicitly document active surveillance discussion (especially important in elderly/frail Medicare beneficiaries) and state clear clinical triggers for intervention (e.g., interval tumor growth > 0.3–0.5 cm/year, biopsy-proven clear-cell or higher-grade RCC, tumor approaching 3.0–4.0 cm, or life expectancy warranting definitive oncologic control).
- [ ] **Rationale for Percutaneous Cryoablation**:
  - Percutaneous approach minimizes morbidity and hospital stay compared with surgical/laparoscopic ablation (AUA 2021 Guideline).
  - Cryoablation enables direct CT/MR visualization of the hypodense ice ball (ensuring ≥ 5 mm circumferential ablation margin), lowers risk of collecting-system/ureteral thermal stricture near central lesions vs. RFA/MWA, and mitigates vascular heat-sink.

---

## (d) Required Imaging Modalities and Exact Numeric Measurements

- [ ] **Multiphasic Renal Mass Protocol Imaging**: Contrast-enhanced **Abdomen/Pelvis CT** (non-contrast, corticomedullary/nephrographic, excretory phases) OR **Abdomen/Pelvis MR** (with/without gadolinium):
  - **Enhancement Confirmation**: Solid renal mass demonstrating measurable enhancement (**≥ 15–20 HU** on CT or **> 15% enhancement** on subtracted MR), ruling out simple cysts and classic macroscopic fat-containing AML.
  - **Exact 3-Axis & Maximum Tumor Diameter (cm)**: Exact maximum diameter (**≤ 3.0 cm** vs. **3.1–4.0 cm**) and growth velocity (cm/year) if prior scans exist.
  - **Anatomical Location & RENAL Nephrometry Score**: Laterality (`Right`/`Left`), polar location, exophytic vs. endophytic fraction, **RENAL Nephrometry Score** (4–12), and exact distance (**mm**) to collecting system/sinus, ureter, colon/small bowel, pancreas, liver, spleen, or adrenal gland.
  - **Protective Adjunct Plan**: Specify planned **hydrodissection**, pneumodissection, or retrograde ureteral **pyeloperfusion** when adjacent critical organs are within **< 5–10 mm**.
  - **Imaging Supervision & Permanent Record (For `77013`/`77022`/`76940` Audit Compliance)**: Save scout, probe-placement, active ice-ball monitoring, and post-ablation images in PACS and dictate a formal imaging interpretation in the operative note.
- [ ] **Metastatic Staging Imaging**: Recent **Chest CT** or **Chest X-ray** (plus abdominal/pelvic CT/MR) confirming **N0M0** localized disease with no renal vein/IVC thrombus.
- [ ] **Baseline Labs**: Recent **serum creatinine / eGFR (mL/min/1.73m²)**, **CBC** (platelets ≥ 50,000/µL), **INR** (≤ 1.5) / **aPTT**, anticoagulation hold plan, and **urinalysis/urine culture**.

---

## (e) Specialist Consults, Biopsy Requirement, and Exclusions

### Required Consults & Tissue Diagnosis
- [ ] **Urology Consultation / Multidisciplinary Tumor Board**: Documented evaluation by a urologist confirming clinical stage cT1aN0M0, discussion of partial nephrectomy and active surveillance, and multidisciplinary concurrence for percutaneous cryoablation.
- [ ] **Mandatory Percutaneous Renal Mass Biopsy (RMB)**: Core needle biopsy (`50200`) performed **prior to** or **concurrently during the same session** as ablation per AUA 2021, NCCN, and SIR guidelines to confirm malignancy/histology and guide post-ablation surveillance.
- [ ] **Anesthesia / Medical Clearance**: Pre-procedural risk stratification for sedation/MAC or general anesthesia.

### Exclusions (Must Explicitly Document as Absent)
- [ ] **Metastatic or Nodal Disease (> cT1N0M0)**: Regional lymphadenopathy or distant metastases (unless explicit palliative/oligometastatic rationale documented).
- [ ] **Renal Vein or IVC Tumor Thrombus**: Vascular tumor invasion precludes curative focal ablation.
- [ ] **Uncorrectable Coagulopathy / Severe Thrombocytopenia**: Uncorrected INR > 1.5–1.8, platelets < 50,000/µL, or inability to safely hold high-risk antithrombotics.
- [ ] **Active Infection**: Untreated UTI, pyelonephritis, or sepsis.
- [ ] **Unmitigable Anatomical Contraindication**: Direct involvement or unsafe proximity to bowel, pancreas, ureter, or central hilum unprotectable via hydrodissection/pyeloperfusion.
- [ ] **Benign Macroscopic Fat-Containing Angiomyolipoma (AML)**: Classic fat-containing AML on CT/MR (manage via surveillance or selective arterial embolization rather than cryoablation).

---

## (f) Landmark Guidelines and Clinical Evidence (Required for Assessment / Appeals)

1. **AUA 2021 Renal Mass and Localized Renal Cancer Guideline**
   - Campbell SC, Clark PE, Chang SS, et al. *Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-Up: AUA Guideline: Part I*. *J Urol*. 2021;206(2):199–208. doi:10.1097/JU.0000000000001911. (Companion Part II: *J Urol*. 2021;206(2):209–218. doi:10.1097/JU.0000000000001912.)
   - **Key Takeaway**: Recommends thermal ablation as an alternate option for **cT1a solid renal masses < 3 cm** (*Moderate Recommendation; Grade C*), endorses **percutaneous technique over surgical ablation** (*Moderate Recommendation; Grade C*), and directs **renal mass biopsy prior to ablation**.

2. **NCCN Clinical Practice Guidelines in Oncology: Kidney Cancer**
   - Motzer RJ, Jonasch E, Agarwal N, et al. *NCCN Guidelines® Insights: Kidney Cancer, Version 2.2024*. *J Natl Compr Canc Netw*. 2024;22(1):4–16. (See also *Version 3.2022*, *J Natl Compr Canc Netw*. 2022;20(1):71–90.)
   - **Key Takeaway**: Establishes thermal ablation (cryoablation, RFA, MWA) as a Category 2A primary option for clinical Stage I (**cT1a**, ideally **≤ 3.0 cm**) renal masses—particularly in poor surgical candidates and nephron-sparing settings—and recommends core needle biopsy prior to or concurrent with ablation.

3. **SIR Position Statement & Quality Improvement Standards on Percutaneous Renal Ablation (2020)**
   - Morris CS, Baerlocher MO, Dariushnia SR, et al. *Society of Interventional Radiology Position Statement on the Role of Percutaneous Ablation in Renal Cell Carcinoma: Endorsed by the Canadian Association for Interventional Radiology and the Society of Interventional Oncology*. *J Vasc Interv Radiol*. 2020;31(2):189–194.e3. (Companion QI Standards: Gunn AJ, Parikh NS, Bhatia S. *J Vasc Interv Radiol*. 2020;31(2):195–201.e3.)
   - **Key Takeaway**: Affirms percutaneous cryoablation as a safe, durable nephron-sparing therapy for cT1a (and select cT1b) RCC with comparable long-term cancer-specific survival and lower morbidity than partial nephrectomy.

4. **Mayo Clinic Long-Term Comparative Cohort Study (Andrews et al., 2019)**
   - Andrews JR, Atwell T, Schmit G, et al. *Oncologic Outcomes Following Partial Nephrectomy and Percutaneous Ablation for cT1 Renal Masses*. *Eur Urol*. 2019;76(2):244–251. doi:10.1016/j.eururo.2019.04.026.
   - **Key Takeaway**: Evaluated **1,798 patients** with cT1N0M0 renal masses; 5-year cancer-specific survival for **cT1a** lesions was **99%** with partial nephrectomy, **96%** with RFA, and **100%** with percutaneous cryoablation.

> **Primary-Source Citation Note**: Cite the full *NCCN Clinical Practice Guidelines in Oncology: Kidney Cancer* for localized cT1a ablation (Motzer et al., *JNCCN* 2024;22:4–16 covers systemic therapy for advanced RCC). SIR 2020 renal ablation guidance comprises two consecutive companion papers: Morris et al. (*JVIR* 2020;31:189–194, PMID 31917025) and Gunn et al. (*JVIR* 2020;31:195–201.e3, PMID 31917026).
