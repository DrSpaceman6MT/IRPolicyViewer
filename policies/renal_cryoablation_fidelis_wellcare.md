# Prior-Authorization Policy Checklist: Percutaneous Renal Tumor Cryoablation — Fidelis Care / Wellcare (Centene)

- **Procedure**: Percutaneous Renal Tumor Cryoablation (Image-Guided Renal Cryotherapy)
- **Primary CPT Code**: `50593` — *Ablation, renal tumor(s), unilateral, percutaneous, cryotherapy*
  - **Laterality & Bundling Nuances**: `50593` reports percutaneous cryoablation of one or more tumors in a single kidney per session. For same-session bilateral renal cryoablation, verify Fidelis/Wellcare bilateral rules (`50593-50` on a single claim line per Medicare/NY Medicaid conventions). Per the AMA CPT parenthetical under `50593`, **imaging guidance and ablation monitoring are NOT bundled into `50593`** and are separately reportable: `77013` (*CT guidance/monitoring for parenchymal tissue ablation* — standard), `77022` (*MR guidance/monitoring*), or `76940` (*US guidance/monitoring*; append `-26` for professional component in facility settings; verify current quarterly NCCI PTP edits and NY eMedNY / Centene coding policies).
- **Related / Alternate CPT Codes**: `50200` (*Renal biopsy; percutaneous, by trocar or needle* — reportable with `RT`/`LT` and `-59`/`-XU` when done prior to or concurrently with `50593` per NCCI edits); `50592` (*percutaneous RFA*); `50542` (*laparoscopic renal mass ablation*); `50250` (*open cryosurgical renal mass ablation*)
- **Common ICD-10-CM Codes**: `C64.1` / `C64.2` (Malignant neoplasm of right/left kidney, except renal pelvis), `D41.01` / `D41.02` (Neoplasm of uncertain behavior of right/left kidney), `D30.01` / `D30.02` (Benign neoplasm of right/left kidney — high denial risk); supporting codes: `Z90.5` (Solitary kidney), `N18.3`–`N18.5` (CKD Stages 3–5), `Q85.83` (Von Hippel-Lindau syndrome)
- **Payer**: Fidelis Care (New York Medicaid Managed Care, Essential Plan, Child Health Plus, Qualified Health Plans / Ambetter) and Wellcare (Centene Medicare Advantage)
- **Official Policy Reference**: **No standalone publicly published Centene `CP.MP` clinical policy dedicated exclusively to percutaneous renal cryoablation**; Centene subsidiaries (Fidelis Care and Wellcare) **require Prior Authorization for `50593`** and adjudicate medical necessity using **InterQual® / MCG clinical criteria**, **NCCN Clinical Practice Guidelines in Oncology (Kidney Cancer)**, NY State Medicaid (eMedNY) guidance, and CMS Original Medicare / NGS MAC rules (for Wellcare Medicare Advantage).
- **Verification Note**: Always verify current prior-authorization lookup tools (`Fidelis Care Provider Portal` / `Wellcare Pre-Auth Check Tool`) by member line of business before scheduling. Never include patient PHI in template files.

---

## (a) Coverage Status

- **Status**: **Covered (Medically Necessary with Mandatory Prior Authorization)** across Centene Medicaid, Marketplace/QHP, and Wellcare Medicare Advantage lines when InterQual®/NCCN criteria are met for localized cT1a RCC **≤ 4.0 cm** (optimal **≤ 3.0 cm**).
- **Size & Clinical Subgroup Distinctions**:
  - **Localized cT1a ≤ 3.0 cm (Optimal NCCN/AUA Tier) & 3.1–4.0 cm (InterQual/Centene Threshold ≤ 4.0 cm)**: **Medically Necessary / Covered with PA** for suspected or biopsy-proven localized RCC **≤ 4.0 cm** when **at least one** of the following clinical criteria is documented:
    1. **Poor / High-Risk Surgical Candidate**: Significant comorbidities, frailty, advanced age, or poor performance status making open or minimally invasive partial/radical nephrectomy high-risk or contraindicated.
    2. **Imperative Nephron-Sparing Indication**: **Solitary kidney**, **pre-existing renal insufficiency / CKD (eGFR ≤ 60 mL/min/1.73m²)** where surgical resection risks dialysis or severe functional decline, **bilateral/multifocal renal tumors**, or **hereditary RCC syndromes** (e.g., Von Hippel-Lindau disease, HPRC, BHD).
  - **cT1b Renal Masses (> 4.0 cm)**: **Investigational / Denied on Initial PA** unless exceptional peer-to-peer medical necessity is demonstrated (medically inoperable patient, solitary kidney salvage, multidisciplinary tumor board consensus, or palliative local control).
  - **Standard Healthy Surgical Candidates (Normal Contralateral Kidney)**: Frequently denied on Fidelis Care Medicaid/Commercial initial PA review if surgical risk or renal-preservation criteria are omitted; partial nephrectomy is viewed as standard of care. (For Wellcare Medicare Advantage, CMS/NCCN standards are slightly more flexible for ≤ 3.0 cm after documented urology counseling, but still strongly benefit from explicit risk/CKD documentation.)
  - **Benign Renal Masses (Angiomyolipoma / Oncocytoma)**: **Not Medically Necessary / Non-Covered** for routine benign fat-containing angiomyolipoma (AML — managed via surveillance or arterial embolization if ≥ 4.0 cm or bleeding) or biopsy-proven benign oncocytoma. When performing concurrent biopsy + cryoablation on an indeterminate enhancing solid mass, document pre-ablation radiologic inability to exclude RCC (`D41.01`/`D41.02`).

---

## (b) Clinical Stage and Patient Selection Criteria

- [ ] **Clinical Stage**: Localized **cT1aN0M0** solid enhancing renal mass (biopsy-proven or radiologically suspected RCC without regional nodal or distant metastatic disease).
- [ ] **Exact Tumor Diameter**: Maximum diameter **≤ 4.0 cm** (explicitly highlight **≤ 3.0 cm** whenever applicable per AUA/NCCN optimal thermal ablation criteria).
- [ ] **Primary Medical-Necessity Qualifiers (Document At Least ONE Explicitly for PA)**:
  - [ ] **Surgical Risk / Inoperability**: Document **ASA Physical Status Class** (ASA III–IV), **ECOG Performance Status**, **Charlson Comorbidity Index**, and specific medical/surgical contraindications (severe COPD, heart failure/CAD, uninterruptible anticoagulation/DAPT, cirrhosis, morbid obesity, hostile abdomen/prior surgeries, frailty).
  - [ ] **Imperative Nephron-Sparing Indication**:
    - [ ] **Solitary kidney** (`Z90.5`) or non-functioning contralateral kidney
    - [ ] **Pre-existing CKD / renal insufficiency** (**eGFR ≤ 60 mL/min/1.73m²**, CKD Stage 3–5)
    - [ ] **Bilateral synchronous or metachronous renal tumors**
    - [ ] **Hereditary RCC syndrome** (VHL, HPRC, BHD, tuberous sclerosis)
  - [ ] **Informed Patient Counseling**: Documented multidisciplinary discussion of partial nephrectomy, active surveillance, and percutaneous cryoablation tradeoffs.

---

## (c) Surgical Alternatives Considered and Conservative / Surveillance Context

- [ ] **Partial Nephrectomy (Reference Standard)**: Document urology evaluation of partial nephrectomy (robotic, laparoscopic, or open) and detail specific reasons why surgical resection is contraindicated or carries prohibitive perioperative/renal risk.
- [ ] **Radical Nephrectomy**: Document why radical nephrectomy is inappropriate due to unacceptable loss of functional nephrons.
- [ ] **Active Surveillance (AS)**: Explicitly document that active surveillance was discussed and clarify why active treatment is favored (e.g., interval tumor growth > 0.3–0.5 cm/year, biopsy-proven clear-cell or higher-grade RCC, lesion approaching 3.0–4.0 cm, or life expectancy supporting curative intent).
- [ ] **Rationale for Percutaneous Cryoablation**:
  - Percutaneous approach minimizes procedural morbidity and inpatient length of stay compared to laparoscopic/open ablation (AUA 2021 Guideline).
  - Cryoablation provides direct CT/MR visualization of the ice ball (confirming ≥ 5 mm margin), lower risk of thermal collecting-system/ureteral stricture near central lesions vs. RFA/MWA, and less vascular heat-sink.

---

## (d) Required Imaging Modalities and Exact Numeric Measurements

- [ ] **Multiphasic Renal Mass Protocol Imaging**: Contrast-enhanced **Abdomen/Pelvis CT** (non-contrast, corticomedullary/nephrographic, excretory phases) OR **Abdomen/Pelvis MR** (with/without gadolinium):
  - **Enhancement Confirmation**: Solid renal mass with measurable enhancement (**≥ 15–20 HU** on CT or **> 15% enhancement** on subtracted MR), ruling out simple cysts and classic macroscopic fat-containing AML.
  - **Exact 3-Axis & Maximum Tumor Diameter (cm)**: Exact maximum diameter (**≤ 3.0 cm** vs. **3.1–4.0 cm**) and interval growth kinetics if prior surveillance imaging exists.
  - **Anatomical Location & RENAL Nephrometry Score**: Laterality (`Right`/`Left`), polar location, exophytic vs. endophytic fraction, **RENAL Nephrometry Score** (4–12), and exact distance (**mm**) to collecting system/sinus, ureter, colon/small bowel, pancreas, liver, spleen, or adrenal gland.
  - **Protective Adjunct Plan**: Document planned **hydrodissection**, pneumodissection, or retrograde ureteral **pyeloperfusion** if critical organs are within **< 5–10 mm**.
- [ ] **Metastatic Staging Imaging**: Recent **Chest CT** or **Chest X-ray** (plus abdominal/pelvic CT/MR) confirming **N0M0** localized disease with no renal vein/IVC thrombus.
- [ ] **Baseline Labs**: Recent **serum creatinine / eGFR (mL/min/1.73m²)**, **CBC** (platelets ≥ 50,000/µL), **INR** (≤ 1.5) / **aPTT**, anticoagulation hold plan, and **urinalysis/urine culture**.

---

## (e) Specialist Consults, Biopsy Requirement, and Exclusions

### Required Consults & Tissue Diagnosis
- [ ] **Urology Consultation / Tumor Board**: Documented urology consultation confirming clinical stage cT1aN0M0, counseling on surgical and surveillance options, and multidisciplinary referral for percutaneous cryoablation (critical attachment for Fidelis/Wellcare PA submission).
- [ ] **Mandatory Percutaneous Renal Mass Biopsy (RMB)**: Core needle biopsy (`50200`) performed **prior to** or **concurrently during the same session** as ablation per AUA 2021, NCCN, and SIR guidelines to confirm malignancy/histology and guide post-ablation surveillance.
- [ ] **Anesthesia / Medical Clearance**: Pre-procedural risk stratification for sedation/MAC or general anesthesia.

### Exclusions (Must Explicitly Document as Absent)
- [ ] **Metastatic or Nodal Disease (> cT1N0M0)**: Regional lymphadenopathy or distant metastases (unless explicit palliative/oligometastatic exception).
- [ ] **Renal Vein or IVC Tumor Thrombus**: Vascular tumor invasion precludes curative focal ablation.
- [ ] **Uncorrectable Coagulopathy / Severe Thrombocytopenia**: Uncorrected INR > 1.5–1.8, platelets < 50,000/µL, or uninterruptible high-risk antithrombotic therapy.
- [ ] **Active Infection**: Untreated UTI, pyelonephritis, or sepsis.
- [ ] **Unmitigable Anatomical Contraindication**: Direct involvement or unsafe proximity to bowel, pancreas, ureter, or central hilum unprotectable via hydrodissection/pyeloperfusion.
- [ ] **Benign Macroscopic Fat-Containing Angiomyolipoma (AML)**: Classic fat-containing AML on CT/MR (not covered for cryoablation; manage via surveillance or selective arterial embolization).

---

## (f) Landmark Guidelines and Clinical Evidence (Required for Assessment / Appeals)

1. **AUA 2021 Renal Mass and Localized Renal Cancer Guideline**
   - Campbell SC, Clark PE, Chang SS, et al. *Renal Mass and Localized Renal Cancer: Evaluation, Management, and Follow-Up: AUA Guideline: Part I*. *J Urol*. 2021;206(2):199–208. doi:10.1097/JU.0000000000001911. (Companion Part II: *J Urol*. 2021;206(2):209–218. doi:10.1097/JU.0000000000001912.)
   - **Key Takeaway**: Recommends thermal ablation as an alternate option for **cT1a solid renal masses < 3 cm** (*Moderate Recommendation; Grade C*), specifies **percutaneous technique is preferred over surgical ablation** (*Moderate Recommendation; Grade C*), and directs **renal mass biopsy prior to ablation**.

2. **NCCN Clinical Practice Guidelines in Oncology: Kidney Cancer**
   - Motzer RJ, Jonasch E, Agarwal N, et al. *NCCN Guidelines® Insights: Kidney Cancer, Version 2.2024*. *J Natl Compr Canc Netw*. 2024;22(1):4–16. (See also *Version 3.2022*, *J Natl Compr Canc Netw*. 2022;20(1):71–90.)
   - **Key Takeaway**: Recognizes thermal ablation (cryoablation, RFA, MWA) as a Category 2A primary option for Stage I (**cT1a**, ideally **≤ 3.0 cm**) renal masses—especially in poor surgical candidates and nephron-sparing settings—and recommends core needle biopsy prior to or concurrent with ablation.

3. **SIR Position Statement & Quality Improvement Standards on Percutaneous Renal Ablation (2020)**
   - Morris CS, Baerlocher MO, Dariushnia SR, et al. *Society of Interventional Radiology Position Statement on the Role of Percutaneous Ablation in Renal Cell Carcinoma: Endorsed by the Canadian Association for Interventional Radiology and the Society of Interventional Oncology*. *J Vasc Interv Radiol*. 2020;31(2):189–194.e3. (Companion QI Standards: Gunn AJ, Parikh NS, Bhatia S. *J Vasc Interv Radiol*. 2020;31(2):195–201.e3.)
   - **Key Takeaway**: Affirms percutaneous cryoablation as a safe, highly effective nephron-sparing option for cT1a (and select cT1b) RCC with comparable long-term cancer-specific survival and lower morbidity than partial nephrectomy.

4. **Mayo Clinic Long-Term Comparative Cohort Study (Andrews et al., 2019)**
   - Andrews JR, Atwell T, Schmit G, et al. *Oncologic Outcomes Following Partial Nephrectomy and Percutaneous Ablation for cT1 Renal Masses*. *Eur Urol*. 2019;76(2):244–251. doi:10.1016/j.eururo.2019.04.026.
   - **Key Takeaway**: In **1,798 patients** with cT1N0M0 renal masses, 5-year cancer-specific survival for **cT1a** lesions was **99%** with partial nephrectomy, **96%** with RFA, and **100%** with percutaneous cryoablation.

> **Primary-Source Citation Note**: Cite the full *NCCN Clinical Practice Guidelines in Oncology: Kidney Cancer* for localized cT1a ablation (Motzer et al., *JNCCN* 2024;22:4–16 covers systemic therapy for advanced RCC). SIR 2020 renal ablation guidance comprises two consecutive companion papers: Morris et al. (*JVIR* 2020;31:189–194, PMID 31917025) and Gunn et al. (*JVIR* 2020;31:195–201.e3, PMID 31917026).
