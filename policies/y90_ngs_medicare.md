# Prior-Authorization Policy Checklist: Y90 Radioembolization (TARE / SIRT) — NGS Medicare (MAC Jurisdiction K / 6)

- **Procedure**: Yttrium-90 (Y-90) Transarterial Radioembolization (TARE) / Selective Internal Radiation Therapy (SIRT) using glass (TheraSphere) or resin (SIR-Spheres) microspheres
- **Primary CPT Codes**:
  - `37243` — *Vascular embolization or occlusion, inclusive of all radiological supervision and interpretation, intraprocedural roadmapping, and imaging guidance necessary to complete the intervention; for tumors, organ ischemia, or infarction*
  - `79445` — *Radiopharmaceutical therapy, by intra-arterial particulate administration*
- **Pre-Treatment Mapping Codes (Separate Session)**: Selective hepatic/visceral angiography (`36245`–`36248`, `75726`, `75774`) and Tc-99m MAA SPECT/CT shunt study (`78803` / `78830` / `78831`, `A9540`); prophylactic coil embolization (`37242` if indicated)
- **Device / Supply HCPCS Codes (Medicare-Specific)**:
  - `C2616` — *Brachytherapy source, non-stranded, yttrium-90, per source* (Hospital OPPS pass-through / brachytherapy reporting)
  - `Q3001` — *Radioelements for brachytherapy, any type, each* (where specified by MAC/setting guidance)
  - **Billing Alert**: **Do NOT bill HCPCS `S2095` to Traditional Medicare** — `S`-codes are non-Medicare commercial codes and will reject/deny under Original Medicare.
- **Common ICD-10-CM Codes**: `C22.0` (Hepatocellular carcinoma), `C78.7` (Secondary malignant neoplasm of liver and intrahepatic bile duct), `C22.1` (Intrahepatic bile duct carcinoma), `C7B.02` (Secondary neuroendocrine tumor of liver), paired with primary site codes (`C18.9`, `C20`, `C7A.0xx`, `C69.3x`)
- **Payer**: Traditional Fee-for-Service Medicare — **National Government Services (NGS / Wellpoint Federal, eff. April 1, 2026)**, Medicare Administrative Contractor (MAC) for **Jurisdiction K** (New York, CT, MA, ME, NH, RI, VT) and Jurisdiction 6 (IL, MN, WI)
- **Official Policy Reference**: **No standalone CMS National Coverage Determination (NCD) or active NGS Local Coverage Determination (LCD) specific to Y-90 microspheres**; coverage is governed by **CMS NCD `20.28` (*Therapeutic Embolization*)**, **Social Security Act §1862(a)(1)(A) (*Reasonable and Necessary*)**, **FDA Premarket Approvals (PMA)** (**TheraSphere** glass microspheres PMA March 2021 for unresectable HCC; **SIR-Spheres** resin microspheres PMA 2002 for unresectable mCRC liver metastases + expanded PMA July 2025 for unresectable HCC), and CMS-recognized oncology compendia (**NCCN Guidelines**).
- **Verification Note**: Traditional Medicare does not require routine prior authorization for `37243`/`79445`, but claims are subject to post-payment audit (Targeted Probe and Educate [TPE] / RAC / CERT) for medical necessity. Always check the CMS Medicare Coverage Database (MCD) for any newly issued NGS LCD/LCA updates. Never include patient PHI in template files.

---

## (a) Coverage Status

- **Overall Status**: **Covered under Original Medicare (Reasonable & Necessary / CMS NCD `20.28` + FDA PMA + NCCN Compendium)** with **no routine prior authorization required** for Traditional Fee-for-Service Medicare (medical necessity is audited via documentation review). Medicare Advantage plans in WNY must cover at least Original Medicare benefits.
- **Indication-Specific Breakdown (CMS / NGS Medicare Jurisdiction K)**:
  - **Hepatocellular Carcinoma (HCC)**: **Covered (FDA PMA-Approved & Reasonable and Necessary)** — both **TheraSphere** (FDA PMA March 2021, transitioning from prior HDE) and **SIR-Spheres** (expanded FDA PMA July 2025, making SIR-Spheres dual-indicated) hold full FDA Premarket Approval for unresectable HCC; also NCCN-supported for radiation segmentectomy, downstaging, and bridge to liver transplantation.
  - **Metastatic Colorectal Cancer (mCRC) Liver Metastases**: **Covered (FDA PMA-Approved & Reasonable and Necessary)** — **SIR-Spheres** holds FDA PMA approval (2002) for unresectable hepatic metastases from primary colorectal cancer; supported by NCCN Colon/Rectal Guidelines for liver-dominant chemotherapy-refractory/resistant mCRC.
  - **Intrahepatic Cholangiocarcinoma (iCCA)**: **Covered (NCCN Compendium-Supported Reasonable & Necessary)** for unresectable liver-dominant iCCA per NCCN Hepatobiliary / Biliary Tract Guidelines.
  - **Neuroendocrine Tumor (NET) Liver Metastases**: **Covered (NCCN Compendium-Supported Reasonable & Necessary)** for unresectable, liver-dominant symptomatic or progressive NET hepatic metastases per NCCN Neuroendocrine Tumor Guidelines.
  - **Other / Non-CRC Liver Metastases (Uveal Melanoma, Breast Carcinoma, etc.)**: **Case-by-Case Medical Necessity (Claim-Level Audit Risk)** — covered only when reasonable and necessary with strong peer-reviewed and NCCN compendium support (strongest for liver-only uveal melanoma); non-compendium off-label primaries carry significant post-payment denial risk unless robustly justified by multidisciplinary tumor board and published evidence (consider Advance Beneficiary Notice [ABN] discussion when off-compendium).

---

## (b) Clinical Performance Status and Disease Burden

- [ ] **Performance Status**: **ECOG 0–2** (optimal **ECOG 0–1**; or **KPS ≥ 70%**).
- [ ] **Hepatic Functional Reserve**: **Child-Pugh Class A (5–6)** or well-compensated **Child-Pugh Class B7** (document exact Child-Pugh score and ALBI grade to establish safety and medical necessity for audit readiness).
- [ ] **Life Expectancy**: Expected survival **≥ 3 months**.
- [ ] **Disease Burden & Localization**: **Liver-only or liver-dominant** unresectable hepatic malignancy without life-limiting extrahepatic disease.
- [ ] **Treatment Intent**: Explicitly document unresectable tumor control, **bridge to liver transplantation** / downstaging, **ablative radiation segmentectomy**, or **radiation lobectomy** for FLR hypertrophy.

---

## (c) Prior Therapies and Multidisciplinary Failure / Unsuitability

- [ ] **Surgical & Local Ablative Unsuitability**: Document hepatobiliary surgical assessment confirming unresectability / medical inoperability and why percutaneous thermal ablation (RFA/MWA) is infeasible (size > 3 cm, multifocal disease, vascular/biliary proximity, or inadequate FLR).
- [ ] **Systemic Therapy History (Audit-Critical for Metastatic Disease)**:
  - **mCRC**: Document prior systemic chemotherapy regimens (e.g., FOLFOX, FOLFIRI ± targeted biologics), progression/refractoriness, or intolerance/contraindication (and align with FDA labeling / NCCN guidelines).
  - **NETs**: Document prior somatostatin analogs (octreotide/lanreotide) and/or systemic therapy status with persistent symptoms or hepatic tumor progression.
  - **iCCA / Other Metastases**: Document systemic therapy regimens (e.g., gemcitabine/cisplatin ± durvalumab for iCCA) and multidisciplinary rationale for Y-90 TARE.
- [ ] **Prior Locoregional / Radiation Therapy History**: Document prior TACE, thermal ablation, prior Y-90 treatments (date, treated lobe/segment, radiographic response, and hepatic recovery), and absence of prohibitive prior external beam hepatic radiation.
- [ ] **Multidisciplinary Tumor Board Concurrence**: Formal Hepatobiliary / GI Tumor Board consensus documented in the medical record (primary defense against Medicare TPE/RAC medical-necessity audits).

---

## (d) Pre-Procedural Imaging, Labs, and Dosimetry Measurements

- [ ] **Cross-Sectional Multiphasic Liver Imaging**: Triphasic contrast **CT** or dynamic contrast **MR** of the abdomen (within **30–60 days**) plus chest/abdomen/pelvis staging `CT` or `PET-CT`:
  - **Exact Tumor Measurements**: Number of lesions, exact diameters (cm), Couinaud segmental/lobar location, and histologic or LI-RADS 5 diagnosis.
  - **Hepatic Tumor Burden**: Estimated **% liver parenchymal involvement** (target **< 50%–70%**).
  - **Portal Vein & Arterial Anatomy**: Portal vein patency vs. **PVT** extent (segmental, lobar, or main trunk) and hepatic arterial anatomy.
- [ ] **Pre-Treatment Mapping Angiography & Tc-99m MAA SPECT/CT**:
  - **Visceral Angiography**: Selective hepatic arterial mapping identifying variant anatomy and documenting coil embolization or distal catheter isolation of extrahepatic GI vessels (gastroduodenal, right gastric, falciform arteries).
  - **Lung Shunt Fraction (LSF)**: Calculated via Tc-99m MAA SPECT/CT — **LSF < 20%** and projected **lung absorbed dose < 30 Gy** per single session and **< 50 Gy** cumulative lifetime.
  - **Zero Uncorrectable GI Shunting**: Confirm no uncorrectable GI radiotracer uptake on Tc-99m MAA SPECT/CT.
- [ ] **Dosimetry Plan & Written Directive**: Document FDA PMA-approved device (**TheraSphere** glass vs. **SIR-Spheres** resin), NRC-compliant written directive signed by Authorized User, dosimetry calculation model (personalized partition / multi-compartment / MIRD), perfused target volume (mL), target tumor absorbed dose (**≥ 205 Gy** per DOSISPHERE-01; **≥ 400 Gy** for ablative radiation segmentectomy per LEGACY), and normal perfused liver dose constraint.
- [ ] **Baseline Labs (Within 14–30 Days)**:
  - **Total Bilirubin**: **≤ 2.0 mg/dL** (absence of uncorrectable biliary obstruction)
  - **Albumin**: **≥ 3.0 g/dL**, AST/ALT **< 5× ULN**
  - **Coagulation & CBC**: INR **≤ 1.5**, platelets **≥ 50,000/µL**
  - **Renal Function**: Serum creatinine / eGFR
  - **Tumor Markers**: AFP (HCC), CEA (mCRC), CA 19-9 (iCCA), or Chromogranin A / 5-HIAA (NET)

---

## (e) Specialist Consults and Exclusions

### Required Consults & Audit-Ready Documentation
- [ ] **Multidisciplinary Liver Tumor Board**: Formal consensus note supporting Y-90 radioembolization.
- [ ] **Hepatobiliary / Transplant Surgery Consultation**: Confirming surgical unresectability or liver transplant bridge/downstaging protocol.
- [ ] **Medical Oncology / Hepatology Consultation**: Confirming systemic therapy status/refractoriness and compensated hepatic reserve.
- [ ] **Interventional Radiology & Authorized User (Radiation Oncology / Nuclear Medicine)**: Signed written directive, NRC-compliant dosimetry calculations, mapping angiogram/Tc-99m MAA report, and post-treatment bremsstrahlung SPECT/CT or Y-90 PET/CT verification.

### Exclusions (Must Explicitly Document as Absent)
- [ ] **Uncorrectable GI tract shunting / reflux** to stomach, duodenum, or pancreas on mapping angiography / Tc-99m MAA SPECT/CT
- [ ] **Prohibitive hepatopulmonary shunting** (**LSF ≥ 20%** or projected lung dose **≥ 30 Gy** single / **≥ 50 Gy** cumulative)
- [ ] **Decompensated cirrhosis / severe hepatic failure**: **Child-Pugh Class C**, total bilirubin **> 2.0 mg/dL**, refractory ascites, or hepatic encephalopathy
- [ ] **Dominant or rapidly progressive extrahepatic disease** or life expectancy **< 3 months**
- [ ] **Prior external beam hepatic RT** exceeding safe normal liver tolerance
- [ ] **Active biliary obstruction**, **severe uncorrectable coagulopathy**, **recent capecitabine** (within 4–8 weeks), or **pregnancy / breastfeeding**

---

## (f) Landmark Trials and Guideline Citations (Required for Assessment / Audit Defense)

1. **LEGACY Study — Solitary Unresectable HCC & FDA PMA Pivotal Trial**
   - Salem R, et al. *Yttrium-90 Radioembolization for the Treatment of Solitary, Unresectable HCC: The LEGACY Study*. *Hepatology*. 2021;74(5):2342–2352. doi:10.1002/hep.31819.
   - **Key Takeaway**: Demonstrated an **88.3% objective response rate** (95% CI: 82.4%–92.4%) in solitary unresectable HCC ≤ 8 cm, serving as the pivotal clinical study behind the March 2021 FDA PMA approval of TheraSphere glass microspheres for unresectable HCC (complemented by the July 2025 FDA PMA expansion of SIR-Spheres for HCC based on DOORwaY90).

2. **DOSISPHERE-01 Phase 2 Multicenter RCT — Personalized Dosimetry in Locally Advanced HCC**
   - Garin E, Tselikas L, Guiu B, et al. *Personalised versus standard dosimetry approach of selective internal radiation therapy in patients with locally advanced hepatocellular carcinoma (DOSISPHERE-01): a randomised, multicentre, open-label phase 2 trial*. *Lancet Gastroenterol Hepatol*. 2021;6(1):17–29. doi:10.1016/S2468-1253(20)30290-9.
   - **Key Takeaway**: Personalized tumor-targeted dosimetry (≥ 205 Gy) vs. standard 120 ± 20 Gy lobar dosing doubled response rates (**71% vs. 36%**) and more than doubled median overall survival (**26.6 vs. 10.7 months**).

3. **EPOCH Phase 3 International RCT — Second-Line mCRC Liver Metastases**
   - Mulcahy MF, et al. *Radioembolization With Chemotherapy for Colorectal Liver Metastases: A Randomized, Open-Label, International, Multicenter, Phase III Trial (EPOCH)*. *J Clin Oncol*. 2021;39(35):3897–3907. doi:10.1200/JCO.21.01839.
   - **Key Takeaway**: Met both primary endpoints in unresectable colorectal liver metastases, improving overall PFS (**8.0 vs. 7.2 months**, HR = **0.69**, *P* = 0.0013) and hepatic PFS (**9.1 vs. 7.2 months**, HR = **0.59**).

4. **MISPHEC Phase 2 Prospective Trial — Unresectable iCCA (Plus NCCN Compendium)**
   - Edeline J, et al. *Radioembolization Plus Chemotherapy for First-line Treatment of Locally Advanced Intrahepatic Cholangiocarcinoma: A Phase 2 Clinical Trial (MISPHEC)*. *JAMA Oncol*. 2020;6(1):51–59. doi:10.1001/jamaoncol.2019.3702.
   - **Key Takeaway**: Achieved **41% RECIST 1.1** (**93%** Choi) objective response, **14-month** median PFS, and **22-month** median OS in locally advanced unresectable iCCA, supporting CMS-recognized **NCCN Clinical Practice Guidelines in Oncology** for HCC, Biliary Tract, Colorectal, and Neuroendocrine hepatic tumors.

> **Primary-Source Billing & Evidence Note**: Medicare HOPD/ASC (POS 19/22/24) bills `C2616` for both TheraSphere and SIR-Spheres (separately paid APC 2616); `Q3001` applies strictly to Physician Office/OBL (POS 11, packaged/unpaid under OPPS); `S2095` is for commercial payers only (never Traditional Medicare). FDA PMAs cover HCC (TheraSphere `P200029`; SIR-Spheres `P990065/S014`) and mCRC with FUDR (SIR-Spheres `P990065`); iCCA and hepatic NETs are NCCN-endorsed off-label uses. EPOCH (Mulcahy et al., *JCO* 2021, PMID 34541864) improved PFS and hepatic PFS (no OS difference).
