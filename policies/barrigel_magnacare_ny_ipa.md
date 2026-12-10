# Prior-Authorization Policy Checklist: Barrigel Rectal Spacer — MagnaCare / NY State IPA (Self-Funded & NYSHIP Context)

- **Procedure**: Transperineal Placement of Biodegradable Hyaluronic Acid Perirectal Spacer (Barrigel®) ± Concurrent Prostate Fiducial Marker Placement
- **Primary CPT Code**: `55874` — *Transperineal placement of biodegradable material, peri-prostatic, single or multiple injection(s), including image guidance, when performed*
- **Related / Concurrent CPT Code**: `55876` — *Placement of interstitial device(s) for radiation therapy guidance (e.g., fiducial markers, dosimeter), prostate, any approach, single or multiple* (reported when gold fiducial seed markers are placed concurrently; apply modifier `-51` / NCCI edits per payer rules)
- **Facility / Supply HCPCS Codes**: `C1889` (*Implantable/insertable device, not otherwise specified*) or `A4649` (*Surgical supply; miscellaneous*) for hospital outpatient/ASC product tracking when required
- **Common ICD-10-CM Codes**: `C61` (Malignant neoplasm of prostate)
- **Payer**: MagnaCare (Regional PPO Network & Third-Party Administrator [TPA] for self-insured employers, labor unions, and Taft-Hartley welfare funds), New York Independent Practice Associations (NY IPAs), and NYSHIP / The Empire Plan context
- **Official Policy Reference**:
  - **No Standalone Unified Corporate Medical Policy**: MagnaCare does **not** publish a single universal corporate medical policy for CPT `55874`; coverage and medical-necessity criteria are governed by each employer/union group's **Summary Plan Description (SPD)** and delegated utilization management (UM) criteria (**InterQual** or **MCG Health** clinical guidelines).
  - **NYSHIP / The Empire Plan Note**: For New York State public employees enrolled in **NYSHIP (The Empire Plan)**, the Medical/Surgical Program is administered by **UnitedHealthcare** — refer to UHC's *Prostate Surgeries and Interventions* policy (`barrigel_uhc.md`) and verify Empire Plan-specific certificate of coverage rules.
- **Verification Note**: Always verify the member's exact group ID, TPA/UM vendor, applicable clinical criteria set (**InterQual** vs. **MCG** vs. UHC for Empire Plan), and prior authorization status prior to scheduling. Never include patient PHI in template files.

---

## (a) Coverage Status

- **Perirectal Biodegradable Spacer (`55874`)**: **Plan-Dependent / Covered with Prior Authorization** under most MagnaCare self-funded groups and NYSHIP (via UHC) when **InterQual / MCG** or UHC medical necessity criteria are met for clinically localized prostate cancer (`C61`) undergoing definitive external-beam radiation therapy (EBRT, IMRT, or SBRT).
- **Concurrent Fiducial Markers (`55876`)**: Covered when ordered by Radiation Oncology for image-guided radiotherapy targeting.
- **Explicit Exclusions**:
  - Plan-specific experimental/investigational exclusions or non-prostate indications.
  - Posterior tumor invasion into the rectum or active perirectal/prostatic infection.

---

## (b) Prostate Cancer Staging & Radiation Treatment Plan

- [ ] **Confirmed Prostate Malignancy**: Histologically confirmed adenocarcinoma of the prostate (`C61`).
- [ ] **Localized Clinical Stage**: Clinically localized prostate cancer (e.g., T1–T2, or T3 without posterior rectal wall invasion) appropriate for definitive radiotherapy.
- [ ] **Risk Stratification**: Document baseline PSA, Gleason score / Grade Group, and clinical T-stage.
- [ ] **Definitive Radiation Plan**: Scheduled external-beam radiation therapy (IMRT, moderate hypofractionation, or SBRT) where reducing rectal radiation dose is clinically indicated.
- [ ] **Treatment Timeline**: Document planned Radiation Oncology simulation timing post-spacer placement.

---

## (c) Radiation Oncologist Coordination & Pre-Procedure Workup

- [ ] **Radiation Oncology Referral & Coordination**: Written referral/consult note from the treating Radiation Oncologist confirming spacer indication, planned EBRT/SBRT regimen, and whether **3 gold fiducial seed markers (`55876`)** are requested concurrently.
- [ ] **Prostate MRI / Posterior Capsule Assessment**: Prior pelvic/prostate MRI reviewed (when obtained) to confirm intact posterior prostatic capsule and absence of rectal wall invasion.
- [ ] **Pre-Procedure Labs**: Baseline **CBC** and **PT/INR** (SIR **High-Risk** bleeding procedure: target **INR < 1.8**, **platelets > 50,000/µL**).
- [ ] **Anticoagulation / Antiplatelet Management**: Document medication review and hold plan per SIR guidelines, including clinic protocol to **hold Aspirin (ASA) for 5 days** prior to placement.
- [ ] **Infection Prevention & Bowel Prep**: Document prophylactic antibiotic plan (per attending preference) and patient instructions for night-before **Fleet enema** and **perineal shave**.

---

## (d) Exclusions & Contraindications (Must Explicitly Document as Absent)

- [ ] **Posterior Extracapsular Extension / Rectal Invasion**: Absent — no clinical or MRI evidence of posterior T3/T4 tumor extension invading Denonvilliers' fascia or the anterior rectal wall.
- [ ] **Active Infection**: Absent — no active perirectal, perineal, prostatic, or urinary tract infection, and no severe acute prostatitis.
- [ ] **Active Rectal / Bowel Pathology**: Absent — no active inflammatory bowel disease flare or acute rectal pathology in the injection pathway.
- [ ] **Hyaluronic Acid Hypersensitivity**: Absent — no known allergy or hypersensitivity to hyaluronic acid.
- [ ] **Uncorrectable Coagulopathy**: Absent — no uncorrectable bleeding diathesis or inability to safely pause anticoagulants/antiplatelets.
- [ ] **Non-Covered Indications**: Confirm procedure is NOT being requested for non-prostate malignancies or without a scheduled definitive radiotherapy plan.

---

## (e) Required Documentation for Prior Authorization

- [ ] **Radiation Oncology Consult / Order**: Confirming `C61` diagnosis, EBRT/SBRT plan, medical necessity for rectal sparing, and request for `55874` (± `55876`).
- [ ] **Pathology & Staging Summary**: Biopsy pathology report, PSA, Gleason score, clinical T-stage, and prostate MRI report (if performed).
- [ ] **IR Consultation Note**: Documenting absence of posterior ECE/rectal invasion and active infection, SIR high-risk bleeding/anticoagulation clearance, sedation plan, and procedural plan (`55874` ± `55876`).
- [ ] **Site of Service & Supply Coding**: Planned outpatient/ASC site of service and HCPCS supply code (`C1889` or `A4649`) if required by facility billing.

---

## (f) Landmark RCT and Guideline Citations

1. **Mariados et al. — Barrigel Stabilized Hyaluronic Acid Pivotal RCT (*JAMA Oncology*, 2023)**
   - Mariados NF, Orio PF III, Schiffman Z, et al. *Hyaluronic Acid Spacer for Hypofractionated Prostate Radiation Therapy: A Randomized Clinical Trial*. *JAMA Oncol*. 2023;9(4):511–518. PMID: `36757690`; doi:`10.1001/jamaoncol.2022.7592`.
   - **Key Takeaway**: Multicenter RCT (n = 201 randomized 2:1; 136 spacer vs. 65 control) in men receiving 60 Gy in 20 fractions; **98.5% (131/133)** of evaluable spacer patients achieved a ≥25% reduction in rectum $V_{54}$ (mean reduction **85.0%**, *P* < .001), and acute grade ≥2 GI toxicity decreased from **13.8% (9/65)** to **2.9% (4/136)** (*P* = .01).
2. **Mariados et al. — Perirectal Hydrogel Spacer Pivotal RCT (*IJROBP*, 2015)**
   - Mariados N, Sylvester J, Shah D, et al. *Hydrogel Spacer Prospective Multicenter Randomized Controlled Pivotal Trial: Dosimetric and Clinical Effects of Perirectal Spacer Application in Men Undergoing Prostate Image Guided Intensity Modulated Radiation Therapy*. *Int J Radiat Oncol Biol Phys*. 2015;92(5):971–977. PMID: `26054865`; doi:`10.1016/j.ijrobp.2015.04.030`.
   - **Key Takeaway**: Established significant rectal dose reduction and reduced late rectal toxicity with transperineal perirectal spacer placement prior to prostate IMRT.
3. **Patel et al. — SIR Periprocedural Bleeding Risk Consensus Guidelines (*JVIR*, 2019)**
   - Patel IJ, Rahim S, Davidson JC, et al. *Society of Interventional Radiology Consensus Guidelines for the Periprocedural Management of Thrombotic and Bleeding Risk in Patients Undergoing Percutaneous Image-Guided Interventions—Part II: Recommendations*. *J Vasc Interv Radiol*. 2019;30(8):1168–1184.
   - **Key Takeaway**: Classifies deep pelvic/periprostatic needle interventions as **High Bleeding Risk** (target INR < 1.8, platelets > 50,000/µL, structured anticoagulant/antiplatelet holds).
