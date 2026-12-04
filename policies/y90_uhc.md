# Prior-Authorization Policy Checklist: Y90 Radioembolization (TARE / SIRT) — UnitedHealthcare (UHC)

- **Procedure**: Yttrium-90 (Y-90) Transarterial Radioembolization (TARE) / Selective Internal Radiation Therapy (SIRT) using glass (TheraSphere) or resin (SIR-Spheres) microspheres
- **Primary CPT Codes**:
  - `37243` — *Vascular embolization or occlusion, inclusive of all radiological supervision and interpretation, intraprocedural roadmapping, and imaging guidance necessary to complete the intervention; for tumors, organ ischemia, or infarction*
  - `79445` — *Radiopharmaceutical therapy, by intra-arterial particulate administration*
- **Pre-Treatment Mapping Codes (Separate Session)**: Selective hepatic/visceral angiography (`36245`–`36248`, `75726`, `75774`) and Tc-99m MAA SPECT/CT shunt study (`78803` / `78830` / `78831`, `A9540`); prophylactic coil embolization (`37242` if indicated)
- **Device / Supply HCPCS Codes**: `C2616` (*Brachytherapy source, non-stranded, yttrium-90, per source*), `Q3001` (*Radioelements for brachytherapy, any type, each*), `S2095` (commercial payer S-code where applicable)
- **Common ICD-10-CM Codes**: `C22.0` (Hepatocellular carcinoma), `C78.7` (Secondary malignant neoplasm of liver and intrahepatic bile duct), `C22.1` (Intrahepatic bile duct carcinoma), `C7B.02` (Secondary neuroendocrine tumor of liver), paired with primary site codes (`C18.9`, `C20`, `C7A.0xx`, `C69.3x`)
- **Payer**: UnitedHealthcare (UHC — Commercial, Individual Exchange, Oxford, Community Plan / Medicaid, and Medicare Advantage)
- **Official Policy Reference**: **UnitedHealthcare Commercial & Individual Exchange Medical Policy `2026T0445CC`** (quarterly variant `2026T0445BB`; Community Plan Medicaid uses state-specific policy IDs) — *Transarterial Radioembolization (TARE)/Selective Internal Radiation Therapy (SIRT) for the Treatment of Malignant Cancers of the Liver*
- **Verification Note**: Always confirm member-specific benefit plan and active quarterly UHC Medical Policy (`uhcprovider.com`) at the time of service. Never include patient PHI in template files.

---

## (a) Coverage Status

- **Overall Status**: **Proven and Medically Necessary** ONLY when **ECOG Performance Status is 0, 1, or 2** AND the malignancy falls within **five strictly enumerated hepatic indications**. **Unproven and Not Medically Necessary (Non-Covered)** for all other primary cancer origins.
- **Indication-Specific Breakdown (UHC Policy `2026T0445CC`)**:
  - **Hepatocellular Carcinoma (HCC)**: **Proven & Medically Necessary** for liver-dominant primary HCC in individuals who are **not surgical candidates**, OR as a **bridge to liver transplantation** (ECOG 0–2 required).
  - **Metastatic Colorectal Cancer (mCRC) Liver Metastases**: **Proven & Medically Necessary** for predominant hepatic metastases from colorectal carcinoma in individuals with **chemotherapy-resistant or refractory disease** (ECOG 0–2 required).
  - **Intrahepatic Cholangiocarcinoma (iCCA)**: **Proven & Medically Necessary** for liver-dominant / unresectable intrahepatic cholangiocarcinoma in individuals who are **not surgical candidates** (ECOG 0–2 required).
  - **Neuroendocrine Tumor (NET) Liver Metastases**: **Proven & Medically Necessary** for liver metastases from neuroendocrine tumors in individuals who are **not surgical candidates**, specifically when **systemic therapy has failed to control symptoms** (ECOG 0–2 required).
  - **Other / Non-CRC Liver Metastases**:
    - **Uveal (Ocular) Melanoma**: **Proven & Medically Necessary** ONLY when metastases are **strictly confined to the liver** (ECOG 0–2 required).
    - **Breast Cancer, Cutaneous Melanoma, Pancreatic, Lung, Prostate, and All Other Primaries**: **Unproven & Not Medically Necessary (Non-Covered)** under standard Commercial and Community Plan policies (requires clinical trial pathway, benefit exception, or NY External Appeal).
- **Medicare Advantage Note**: UHC Medicare Advantage plans must cover Original Medicare reasonable-and-necessary benefits (FDA PMA-approved HCC and mCRC indications plus NCCN compendium-supported hepatic indications) while applying UHC clinical criteria where no CMS NCD/LCD exists.

---

## (b) Clinical Performance Status and Disease Burden

- [ ] **Mandatory Performance Status (Strict UHC Gatekeeper)**: Explicitly document **ECOG Performance Status 0, 1, or 2** in the consultation note (ECOG ≥ 3 triggers automatic denial under `2026T0445CC`).
- [ ] **Hepatic Functional Reserve**: **Child-Pugh Class A (5–6)** or well-compensated **Child-Pugh Class B7** (document exact score and absence of decompensation).
- [ ] **Life Expectancy**: Expected survival **≥ 3 months**.
- [ ] **Disease Burden & Confinement**:
  - **HCC / iCCA / mCRC / NET**: Document **liver-dominant** or **predominant hepatic** disease.
  - **Uveal Melanoma**: Must explicitly document metastases **strictly confined to the liver** (zero active extrahepatic disease on staging imaging).
- [ ] **Treatment Intent**: Explicitly state non-surgical definitive control, bridge to liver transplantation / downstaging, or ablative radiation segmentectomy.

---

## (c) Prior Therapies and Multidisciplinary Failure / Unsuitability

- [ ] **Non-Surgical Candidacy (Required for HCC, iCCA, NET)**: Document hepatobiliary/transplant surgical evaluation confirming tumor is unresectable or patient is medically inoperable (multifocal disease, anatomic location, inadequate FLR, portal hypertension, or prohibitive perioperative risk) and unsuitable for simpler thermal ablation.
- [ ] **Mandatory Prior Systemic Therapy Failure (Strict UHC Criteria)**:
  - **mCRC**: Must explicitly document **chemotherapy-resistant or chemotherapy-refractory** disease (list specific prior systemic regimens, e.g., FOLFOX, FOLFIRI, targeted agents, dates, and radiographic progression or intolerance).
  - **NETs**: Must explicitly document that **systemic therapy** (e.g., somatostatin analogs such as octreotide/lanreotide, targeted therapy, or systemic agents) **failed to control symptoms** (carcinoid syndrome, flushing, diarrhea, secretory/mass symptoms).
- [ ] **Prior Locoregional / Radiation History**: Document prior TACE, thermal ablation, prior Y-90 sessions (response and interval), and any prior external beam liver RT.
- [ ] **Multidisciplinary Tumor Board Concurrence**: UHC explicitly looks for documented multidisciplinary tumor board review supporting non-surgical candidacy and TARE selection.

---

## (d) Pre-Procedural Imaging, Labs, and Dosimetry Measurements

- [ ] **Cross-Sectional Multiphasic Liver Imaging**: Multiphasic contrast **CT** or dynamic contrast **MR** of the abdomen (within **30–60 days**) plus full body staging (`CT` chest/abdomen/pelvis or `PET-CT` — essential to verify liver-dominant disease and strict liver confinement for uveal melanoma):
  - **Exact Tumor Measurements**: Number of lesions, exact diameters (cm), segmental/lobar location, and biopsy or LI-RADS 5 diagnosis.
  - **Hepatic Tumor Burden**: Estimated **% liver parenchymal involvement** (target **< 50%–70%**).
  - **Portal Vein & Arterial Anatomy**: Portal vein patency vs. **PVT** extent (branch/lobar/main) and hepatic arterial anatomy.
- [ ] **Pre-Treatment Mapping Angiography & Tc-99m MAA SPECT/CT**:
  - **Visceral Angiography**: Selective hepatic arterial mapping identifying variants and documenting coil embolization or distal bypass of extrahepatic GI vessels (gastroduodenal, right gastric, falciform arteries).
  - **Lung Shunt Fraction (LSF)**: Calculated via Tc-99m MAA scan — **LSF < 20%** and projected **lung absorbed dose < 30 Gy** single treatment / **< 50 Gy** cumulative.
  - **No Uncorrectable GI Shunting**: Confirm zero uncorrectable GI radiotracer uptake on SPECT/CT.
- [ ] **Dosimetry Plan**: Specify TheraSphere (glass) or SIR-Spheres (resin), dosimetry calculation model (personalized partition / MIRD / BSA), target tumor absorbed dose (**≥ 205 Gy** per DOSISPHERE-01; **≥ 400 Gy** for radiation segmentectomy per LEGACY), and normal perfused liver dose constraint.
- [ ] **Baseline Labs (Within 14–30 Days)**:
  - **Total Bilirubin**: **≤ 2.0 mg/dL** (absence of uncorrectable biliary obstruction)
  - **Albumin**: **≥ 3.0 g/dL**, AST/ALT **< 5× ULN**
  - **Coagulation & CBC**: INR **≤ 1.5**, platelets **≥ 50,000/µL**
  - **Renal Function**: Serum creatinine / eGFR
  - **Tumor Markers**: AFP, CEA, CA 19-9, or Chromogranin A / 5-HIAA as applicable

---

## (e) Specialist Consults and Exclusions

### Required Consults & Multidisciplinary Evaluation
- [ ] **Multidisciplinary Liver Tumor Board**: Formal consensus note (strongly prioritized in UHC documentation audits).
- [ ] **Hepatobiliary / Transplant Surgery Consultation**: Confirming non-surgical candidacy or active liver transplant bridge protocol.
- [ ] **Medical Oncology / Hepatology Consultation**: Confirming chemotherapy resistance/refractoriness (mCRC), failure of systemic symptom control (NET), and hepatic reserve.
- [ ] **Interventional Radiology & Authorized User (Radiation Oncology / Nuclear Medicine)**: Written directive, NRC-compliant dosimetry, and mapping angiogram plan.

### Exclusions (Must Explicitly Document as Absent)
- [ ] **ECOG Performance Status ≥ 3** (explicit UHC exclusion)
- [ ] **Non-covered primary malignancies** (e.g., breast, cutaneous melanoma, pancreatic, lung) or **extrahepatic metastases in uveal melanoma**
- [ ] **Uncorrectable GI tract shunting / reflux** to stomach, duodenum, or pancreas
- [ ] **Prohibitive lung shunting** (**LSF ≥ 20%** or projected lung dose **≥ 30 Gy** single / **≥ 50 Gy** cumulative)
- [ ] **Decompensated cirrhosis / severe hepatic failure**: **Child-Pugh Class C**, total bilirubin **> 2.0 mg/dL**, refractory ascites, or hepatic encephalopathy
- [ ] **Dominant extrahepatic disease** or life expectancy **< 3 months**
- [ ] **Prior external beam hepatic RT** exceeding safe normal liver tolerance, **recent capecitabine** (within 4–8 weeks), or **pregnancy / breastfeeding**

---

## (f) Landmark Trials and Guideline Citations (Required for Assessment / Appeals)

1. **LEGACY Study — Solitary Unresectable HCC & Radiation Segmentectomy**
   - Salem R, et al. *Yttrium-90 Radioembolization for the Treatment of Solitary, Unresectable HCC: The LEGACY Study*. *Hepatology*. 2021;74(5):2342–2352. doi:10.1002/hep.31819.
   - **Key Takeaway**: Demonstrated an **88.3% objective response rate** (95% CI: 82.4%–92.4%) in solitary unresectable HCC ≤ 8 cm, directly supporting FDA PMA approval of TheraSphere glass microspheres for HCC and curative-intent radiation segmentectomy.

2. **DOSISPHERE-01 Phase 2 Multicenter RCT — Personalized Dosimetry in Locally Advanced HCC**
   - Garin E, Tselikas L, Guiu B, et al. *Personalised versus standard dosimetry approach of selective internal radiation therapy in patients with locally advanced hepatocellular carcinoma (DOSISPHERE-01): a randomised, multicentre, open-label phase 2 trial*. *Lancet Gastroenterol Hepatol*. 2021;6(1):17–29. doi:10.1016/S2468-1253(20)30290-9.
   - **Key Takeaway**: Personalized high-dose targeting (≥ 205 Gy to index tumor) vs. standard 120 ± 20 Gy lobar dosimetry significantly increased objective response (**71% vs. 36%**) and median overall survival (**26.6 vs. 10.7 months**).

3. **EPOCH Phase 3 International RCT — Second-Line mCRC Liver Metastases**
   - Mulcahy MF, et al. *Radioembolization With Chemotherapy for Colorectal Liver Metastases: A Randomized, Open-Label, International, Multicenter, Phase III Trial (EPOCH)*. *J Clin Oncol*. 2021;39(35):3897–3907. doi:10.1200/JCO.21.01839.
   - **Key Takeaway**: Phase 3 RCT demonstrating statistically significant improvements in overall PFS (**8.0 vs. 7.2 months**, HR = **0.69**, *P* = 0.0013) and hepatic PFS (**9.1 vs. 7.2 months**, HR = **0.59**) when adding Y-90 TARE to chemotherapy for colorectal liver metastases.

4. **MISPHEC Phase 2 Prospective Trial — Unresectable iCCA (Plus NCCN Guidelines)**
   - Edeline J, et al. *Radioembolization Plus Chemotherapy for First-line Treatment of Locally Advanced Intrahepatic Cholangiocarcinoma: A Phase 2 Clinical Trial (MISPHEC)*. *JAMA Oncol*. 2020;6(1):51–59. doi:10.1001/jamaoncol.2019.3702.
   - **Key Takeaway**: Achieved a **41% RECIST 1.1 response rate** (**93%** Choi), median PFS of **14 months**, and median OS of **22 months** in unresectable iCCA, supporting UHC's affirmative coverage of iCCA alongside **NCCN Clinical Practice Guidelines in Oncology** for HCC, Biliary Tract, Colorectal, NET, and Uveal Melanoma.

> **Primary-Source Billing & Evidence Note**: Medicare HOPD/ASC (POS 19/22/24) bills `C2616` for both TheraSphere and SIR-Spheres (separately paid APC 2616); `Q3001` applies strictly to Physician Office/OBL (POS 11, packaged/unpaid under OPPS); `S2095` is for commercial payers only (never Traditional Medicare). FDA PMAs cover HCC (TheraSphere `P200029`; SIR-Spheres `P990065/S014`) and mCRC with FUDR (SIR-Spheres `P990065`); iCCA and hepatic NETs are NCCN-endorsed off-label uses. EPOCH (Mulcahy et al., *JCO* 2021, PMID 34541864) improved PFS and hepatic PFS (no OS difference).
