# Prior-Authorization Policy Checklist: Percutaneous Renal Tumor Cryoablation — Univera Healthcare (Excellus BCBS)

- **Procedure**: Percutaneous Renal Tumor Cryoablation (Image-Guided Renal Cryotherapy)
- **Primary CPT Code**: `50593` — *Ablation, renal tumor(s), unilateral, percutaneous, cryotherapy*
  - **Laterality & Bundling Nuances**: `50593` reports percutaneous cryoablation of one or more tumors in a single kidney per session. For same-session bilateral renal cryoablation, confirm Excellus/Univera bilateral reporting instructions (`50593-50` vs. `RT`/`LT`). Per the AMA CPT parenthetical under `50593`, **imaging guidance and ablation monitoring are NOT bundled into `50593`** and are separately reportable: `77013` (*CT guidance/monitoring for parenchymal tissue ablation* — standard), `77022` (*MR guidance/monitoring*), or `76940` (*US guidance/monitoring*; append `-26` for professional component in facility settings; confirm quarterly NCCI PTP edits).
- **Related / Alternate CPT Codes**: `50200` (*Renal biopsy; percutaneous, by trocar or needle* — reportable with `RT`/`LT` and `-59`/`-XU` when done prior to or concurrently with `50593` per NCCI edits); `50592` (*percutaneous RFA*); `50542` (*laparoscopic renal mass ablation*); `50250` (*open cryosurgical renal mass ablation*)
- **Common ICD-10-CM Codes**: `C64.1` / `C64.2` (Malignant neoplasm of right/left kidney, except renal pelvis), `D41.01` / `D41.02` (Neoplasm of uncertain behavior of right/left kidney), `D30.01` / `D30.02` (Benign neoplasm of right/left kidney — non-covered under `7.01.111` unless indeterminate pre-biopsy); supporting codes: `Z90.5` (Solitary kidney), `N18.3`–`N18.5` (CKD Stages 3–5), `Q85.83` (Von Hippel-Lindau syndrome)
- **Payer**: Univera Healthcare / Excellus BlueCross BlueShield (Western & Upstate New York — Commercial, Essential Plan/Medicaid, and Medicare Advantage)
- **Official Policy Reference**: **Excellus BCBS / Univera Corporate Medical Policy `7.01.111`** (*Thermal Ablation for Solid Tumor Treatment*; **Current Effective Date: August 21, 2025**; Next Review Date: August 2026; preauthorization typically required via Univera/Excellus Utilization Management or eviCore depending on plan tier)
- **Verification Note**: Always confirm member-specific benefit plan, preauthorization status, and the current effective revision of Policy `7.01.111` via the **Univera Healthcare / Excellus BCBS Provider Portal** prior to scheduling. Never include patient PHI in template files.

---

## (a) Coverage Status

- **Status**: **Covered (Medically Appropriate with Strict Criteria)** under Corporate Medical Policy `7.01.111` (Effective August 21, 2025) for localized renal cell carcinoma (RCC) **≤ 4.0 cm** meeting explicit surgical-ineligibility or renal-preservation criteria.
- **Modality & Guideline Note (`7.01.111`)**: Both cryosurgical ablation and RFA cover localized RCC **≤ 4.0 cm** (whereas **microwave ablation [MWA]** for RCC under `7.01.111` Section III.C is limited to **≤ 3 cm** with biopsy recommended prior to or at time of ablation). Policy Guidelines require H&P documentation of tumor type, rationale for unresectability (if applicable), tumor size, and ablation modality.
- **Size & Clinical Subgroup Distinctions**:
  - **Localized cT1a ≤ 3.0 cm (Optimal AUA/NCCN Tier) & 3.1–4.0 cm (Policy `7.01.111` Threshold ≤ 4.0 cm)**: **Medically Appropriate / Covered** when **BOTH** of the following criteria are met:
    1. **Lesion Size**: Localized renal cell carcinoma measuring **4.0 cm or less (≤ 4.0 cm)** in greatest diameter. *(Highlight **≤ 3.0 cm** whenever met per AUA/NCCN optimal window.)*
    2. **Clinical Status (EITHER of the following)**:
       - **Not a Surgical Candidate**: The individual is not a candidate for standard surgical resection due to **lesion location** or **significant comorbid medical conditions**; **OR**
       - **Imperative Preservation of Kidney Function**: Treatment is necessary to preserve kidney function in individuals with significantly impaired renal status—explicitly defined as having **only one (1) kidney (solitary kidney)** OR **renal insufficiency with GFR < 60 mL/min/m²** (or eGFR < 60 mL/min/1.73m²)—where standard surgical resection is likely to substantially worsen kidney function (also encompasses bilateral tumors and hereditary RCC syndromes such as VHL).
  - **cT1b Renal Masses (> 4.0 cm)**: **Investigational / Not Medically Appropriate** under Policy `7.01.111`. Requires individualized medical-necessity exception, multidisciplinary tumor board documentation, and peer-to-peer review (medically inoperable / salvage / palliative indications).
  - **Standard Healthy Surgical Candidates (Normal Contralateral Kidney)**: **Investigational / Not Medically Appropriate** under Policy `7.01.111` when surgical resection (partial nephrectomy) is safely feasible and no renal-preservation criteria exist.
  - **Benign Renal Masses (Angiomyolipoma / Oncocytoma)**: **Not Medically Appropriate / Investigational** for routine benign fat-containing angiomyolipoma (AML — managed via active surveillance or arterial embolization if ≥ 4.0 cm or bleeding) or biopsy-confirmed benign oncocytoma. For indeterminate enhancing solid renal masses undergoing concurrent biopsy + cryoablation, document pre-ablation radiologic inability to exclude RCC (`D41.01`/`D41.02`).
  - **Univera Medicare Advantage Plans**: Must provide benefits at least as favorable as Original Medicare (CMS / NGS reasonable-and-necessary standards aligned with NCCN/AUA), though Policy `7.01.111` is routinely used for initial utilization screening.

---

## (b) Clinical Stage and Patient Selection Criteria

- [ ] **Clinical Stage**: Localized **cT1aN0M0** solid enhancing renal mass (biopsy-proven or radiologically suspected RCC without nodal or distant metastasis).
- [ ] **Exact Tumor Diameter**: Maximum diameter **≤ 4.0 cm** per Policy `7.01.111` (explicitly highlight **≤ 3.0 cm** when applicable per AUA/NCCN optimal thermal ablation criteria).
- [ ] **Mandatory Policy `7.01.111` Qualifier (Must Document At Least ONE Explicitly)**:
  - [ ] **Non-Surgical Candidate**: Document **ASA Physical Status Class** (ASA III–IV), **ECOG Performance Status**, **Charlson Comorbidity Index**, specific comorbid conditions (cardiopulmonary disease, anticoagulation/DAPT, cirrhosis, morbid obesity, hostile abdomen/prior surgeries, frailty), **OR** unfavorable anatomical lesion location rendering partial nephrectomy excessively morbid.
  - [ ] **Impaired Renal Status / Nephron Preservation**:
    - [ ] **Solitary (single) kidney** (`Z90.5`) or non-functioning contralateral kidney
    - [ ] **Pre-existing renal insufficiency with GFR < 60 mL/min/m²** (CKD Stage 3a–5) where standard surgical resection would substantially worsen kidney function
    - [ ] **Bilateral or multifocal renal tumors**
    - [ ] **Hereditary RCC syndrome** (VHL, HPRC, BHD, tuberous sclerosis)
- [ ] **Informed Patient Counseling**: Document urology/IR shared decision-making (note: Univera/Excellus commercial plans require objective Policy `7.01.111` surgical-risk or GFR/solitary-kidney criteria rather than patient preference alone).

---

## (c) Surgical Alternatives Considered and Conservative / Surveillance Context

- [ ] **Partial Nephrectomy (Reference Standard)**: Explicitly document urology evaluation of robotic, laparoscopic, or open partial nephrectomy and detail the specific comorbid, anesthetic, anatomical, or renal-functional reasons why standard resection is unsuitable.
- [ ] **Radical Nephrectomy**: Document why radical nephrectomy is inappropriate due to unacceptable loss of functional renal parenchyma.
- [ ] **Active Surveillance (AS)**: Explicitly document active surveillance discussion and state the clinical trigger for cryoablation (e.g., interval tumor growth > 0.3–0.5 cm/year, biopsy-proven clear-cell or higher-grade RCC, lesion approaching 3.0–4.0 cm, or life expectancy favoring definitive local control).
- [ ] **Rationale for Percutaneous Cryoablation**:
  - Percutaneous approach minimizes morbidity and hospital stay compared with surgical/laparoscopic ablation (AUA 2021 Guideline).
  - Cryoablation provides direct CT/MR visualization of the hypodense ice ball (ensuring ≥ 5 mm circumferential ablation margin), lower risk of collecting-system/ureteral thermal stricture near central lesions vs. RFA/MWA, and superior multi-probe coverage for 3.0–4.0 cm tumors.

---

## (d) Required Imaging Modalities and Exact Numeric Measurements

- [ ] **Multiphasic Renal Mass Protocol Imaging**: Contrast-enhanced **Abdomen/Pelvis CT** (non-contrast, corticomedullary/nephrographic, excretory phases) OR **Abdomen/Pelvis MR** (with/without gadolinium):
  - **Enhancement Confirmation**: Solid renal mass demonstrating measurable enhancement (**≥ 15–20 HU** on CT or **> 15% enhancement** on subtracted MR), ruling out simple cysts and classic macroscopic fat-containing AML.
  - **Exact 3-Axis & Maximum Tumor Diameter (cm)**: Exact maximum diameter (**≤ 3.0 cm** vs. **3.1–4.0 cm** per `7.01.111`) and growth kinetics (cm/year) if prior scans exist.
  - **Anatomical Location & RENAL Nephrometry Score**: Laterality (`Right`/`Left`), polar location, exophytic vs. endophytic fraction, **RENAL Nephrometry Score** (4–12), and exact distance (**mm**) to collecting system/sinus, ureter, colon/small bowel, pancreas, liver, spleen, or adrenal gland.
  - **Protective Adjunct Plan**: Specify planned **hydrodissection**, pneumodissection, or retrograde ureteral **pyeloperfusion** when critical structures lie within **< 5–10 mm**.
- [ ] **Metastatic Staging Imaging**: Recent **Chest CT** or **Chest X-ray** (plus abdominal/pelvic CT/MR) confirming **N0M0** localized disease with no renal vein/IVC thrombus.
- [ ] **Baseline Labs**: Recent **serum creatinine / eGFR (mL/min/1.73m²)** (essential to document the Policy `7.01.111` **GFR < 60** threshold when applicable), **CBC** (platelets ≥ 50,000/µL), **INR** (≤ 1.5) / **aPTT**, anticoagulation hold plan, and **urinalysis/urine culture**.

---

## (e) Specialist Consults, Biopsy Requirement, and Exclusions

### Required Consults & Tissue Diagnosis
- [ ] **Urology Consultation / Multidisciplinary Tumor Board**: Documented evaluation by a urologist confirming localized cT1aN0M0 staging, surgical/surveillance alternatives counseling, and endorsement of percutaneous cryoablation (critical for `7.01.111` preauthorization).
- [ ] **Mandatory Percutaneous Renal Mass Biopsy (RMB)**: Core needle biopsy (`50200`) obtained **prior to** or **concurrently during the same session** as ablation per AUA 2021, NCCN, and SIR guidelines to confirm malignancy/histology and guide post-ablation surveillance.
- [ ] **Anesthesia / Medical Clearance**: Pre-procedural clearance confirming suitability for sedation/MAC or general anesthesia.

### Exclusions (Must Explicitly Document as Absent)
- [ ] **Metastatic or Nodal Disease (> cT1N0M0)**: Regional lymphadenopathy or distant metastases (unless documented palliative/oligometastatic exception).
- [ ] **Renal Vein or IVC Tumor Thrombus**: Vascular invasion precludes curative percutaneous ablation.
- [ ] **Uncorrectable Coagulopathy / Severe Thrombocytopenia**: Uncorrected INR > 1.5–1.8, platelets < 50,000/µL, or inability to safely hold high-risk antithrombotics.
- [ ] **Active Infection**: Untreated UTI, pyelonephritis, or sepsis.
- [ ] **Unmitigable Anatomical Contraindication**: Direct involvement or unsafe proximity to bowel, pancreas, ureter, or central hilum unprotectable via hydrodissection/pyeloperfusion.
- [ ] **Benign Macroscopic Fat-Containing Angiomyolipoma (AML)**: Classic fat-containing AML on CT/MR (excluded under `7.01.111`; manage via surveillance or arterial embolization).

---

## (f) Landmark Guidelines and Clinical Evidence (Required for Assessment / Appeals)

1. **AUA 2021 Renal Mass and Localized Renal Cancer Guideline**
   - Campbell SC, Clark PE, Chang SS, et al. *Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-Up: AUA Guideline: Part I*. *J Urol*. 2021;206(2):199–208. doi:10.1097/JU.0000000000001911. (Companion Part II: *J Urol*. 2021;206(2):209–218. doi:10.1097/JU.0000000000001912.)
   - **Key Takeaway**: Recommends thermal ablation as an alternate option for **cT1a solid renal masses < 3 cm** (*Moderate Recommendation; Grade C*), prefers a **percutaneous technique over surgical ablation** (*Moderate Recommendation; Grade C*), and directs **renal mass biopsy prior to ablation**.

2. **NCCN Clinical Practice Guidelines in Oncology: Kidney Cancer**
   - Motzer RJ, Jonasch E, Agarwal N, et al. *NCCN Guidelines® Insights: Kidney Cancer, Version 2.2024*. *J Natl Compr Canc Netw*. 2024;22(1):4–16. (See also *Version 3.2022*, *J Natl Compr Canc Netw*. 2022;20(1):71–90.)
   - **Key Takeaway**: Establishes thermal ablation (cryoablation, RFA, MWA) as a Category 2A primary option for clinical Stage I (**cT1a**, ideally **≤ 3.0 cm**) renal masses—particularly in poor surgical candidates and nephron-sparing settings—and recommends core needle biopsy before or concurrent with ablation.

3. **SIR Position Statement & Quality Improvement Standards on Percutaneous Renal Ablation (2020)**
   - Morris CS, Baerlocher MO, Dariushnia SR, et al. *Society of Interventional Radiology Position Statement on the Role of Percutaneous Ablation in Renal Cell Carcinoma: Endorsed by the Canadian Association for Interventional Radiology and the Society of Interventional Oncology*. *J Vasc Interv Radiol*. 2020;31(2):189–194.e3. (Companion QI Standards: Gunn AJ, Parikh NS, Bhatia S. *J Vasc Interv Radiol*. 2020;31(2):195–201.e3.)
   - **Key Takeaway**: Endorses percutaneous cryoablation as a safe, durable nephron-sparing option for cT1a (and select cT1b) RCC with comparable long-term cancer-specific survival and lower morbidity than partial nephrectomy.

4. **Mayo Clinic Long-Term Comparative Cohort Study (Andrews et al., 2019)**
   - Andrews JR, Atwell T, Schmit G, et al. *Oncologic Outcomes Following Partial Nephrectomy and Percutaneous Ablation for cT1 Renal Masses*. *Eur Urol*. 2019;76(2):244–251. doi:10.1016/j.eururo.2019.04.026.
   - **Key Takeaway**: In **1,798 patients** with cT1N0M0 renal masses, 5-year cancer-specific survival for **cT1a** lesions was **99%** with partial nephrectomy, **96%** with RFA, and **100%** with percutaneous cryoablation.

> **Primary-Source Citation Note**: Cite the full *NCCN Clinical Practice Guidelines in Oncology: Kidney Cancer* for localized cT1a ablation (Motzer et al., *JNCCN* 2024;22:4–16 covers systemic therapy for advanced RCC). SIR 2020 renal ablation guidance comprises two consecutive companion papers: Morris et al. (*JVIR* 2020;31:189–194, PMID 31917025) and Gunn et al. (*JVIR* 2020;31:195–201.e3, PMID 31917026).
