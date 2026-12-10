#!/usr/bin/env python3
"""
Verify primary-source citations across policies/*.md, resolve PMID/PMCID/DOI/OA/FDA/CT.gov links,
fetch public-domain abstracts/summaries, check live URL reachability, and write sources/citations.json.
"""

from __future__ import annotations

import concurrent.futures
import datetime as dt
import json
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POLICIES_DIR = ROOT / "policies"
OUT_PATH = ROOT / "sources" / "citations.json"

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36"
)

# Master catalog of every primary clinical source referenced across all 17 procedures.
# Every PubMed/DOI/Trial/FDA entry is live-verified against authoritative APIs below;
# pre-existing identifiers in policies/*.md are NOT blindly trusted—mismatches are flagged.
CATALOG = [
    # --- Shared / Cross-Procedure Guidelines ---
    {
        "id": "patel_2019_sir_bleeding",
        "shortTitle": "Patel et al. (2019) — SIR Periprocedural Bleeding & Thrombotic Risk Guidelines (Part II)",
        "kind": "guideline",
        "procedures": ["*"],
        "matchPatterns": [r"Patel IJ", r"Periprocedural Management of Thrombotic and Bleeding Risk"],
        "doi": "10.1016/j.jvir.2019.04.017",
        "pubmedQuery": '"Society of Interventional Radiology Consensus Guidelines for the Periprocedural Management of Thrombotic and Bleeding Risk"[Title] AND 2019[DP] AND Part II[Title]',
        "expectedYear": "2019",
        "expectedTitleTokens": ["thrombotic", "bleeding", "part ii"],
    },

    # --- aliya_pef ---
    {
        "id": "nct05890872_affinity",
        "shortTitle": "AFFINITY Trial (NCT05890872) — ClinicalTrials.gov Registry",
        "kind": "clinical_trial",
        "procedures": ["aliya_pef"],
        "matchPatterns": [r"NCT05890872", r"AFFINITY Clinical Trial"],
        "nct": "NCT05890872",
    },
    {
        "id": "affinity_cancers_paper",
        "shortTitle": "AFFINITY 6-Month Outcomes Publication (Cancers 2025)",
        "kind": "cohort",
        "procedures": ["aliya_pef"],
        "matchPatterns": [r"NCT05890872", r"AFFINITY Clinical Trial"],
        "doi": "10.3390/cancers17213495",
        "expectedYear": "2025",
        "expectedTitleTokens": ["six-month local control", "pulsed electric field"],
    },
    {
        "id": "fda_510k_aliya_pef",
        "shortTitle": "FDA 510(k) Clearance — Galvanize Aliya PEF System",
        "kind": "fda_clearance",
        "procedures": ["aliya_pef"],
        "matchPatterns": [r"FDA 510\(k\) Clearance \(Aliya"],
        "fdaType": "510k",
        "fdaApplicantQuery": "Galvanize",
        "fdaDeviceNameHint": "Aliya",
    },

    # --- barrigel ---
    {
        "id": "mariados_2023_barrigel",
        "shortTitle": "Mariados et al. (2023) — Barrigel Hyaluronic Acid Spacer Pivotal RCT (JAMA Oncol)",
        "kind": "rct",
        "procedures": ["barrigel"],
        "matchPatterns": [r"36757690", r"10\.1001/jamaoncol\.2022\.7592", r"Barrigel Stabilized Hyaluronic Acid Pivotal RCT"],
        "doi": "10.1001/jamaoncol.2022.7592",
        "expectedYear": "2023",
        "expectedTitleTokens": ["hyaluronic acid spacer", "prostate"],
    },
    {
        "id": "mariados_2015_spaceoar",
        "shortTitle": "Mariados et al. (2015) — Hydrogel Spacer Pivotal RCT (IJROBP)",
        "kind": "rct",
        "procedures": ["barrigel"],
        "matchPatterns": [r"26054865", r"26216933", r"10\.1016/j\.ijrobp\.2015\.04\.030", r"Perirectal Hydrogel Spacer Pivotal RCT"],
        "doi": "10.1016/j.ijrobp.2015.04.030",
        "expectedYear": "2015",
        "expectedTitleTokens": ["hydrogel spacer", "prostate"],
    },

    # --- brto & tips ---
    {
        "id": "luo_2021_brto_rct",
        "shortTitle": "Luo et al. (2021) — BRTO vs. Endoscopic Cyanoacrylate RCT (Hepatology)",
        "kind": "rct",
        "procedures": ["brto"],
        "matchPatterns": [r"33445218", r"10\.1002/hep\.31718", r"Luo et al\. Randomized Controlled Trial"],
        "doi": "10.1002/hep.31718",
        "expectedYear": "2021",
        "expectedTitleTokens": ["cyanoacrylate", "balloon-occluded"],
    },
    {
        "id": "kaplan_2024_aasld",
        "shortTitle": "Kaplan et al. (2024) — AASLD Portal Hypertension & Varices Guidance (Hepatology)",
        "kind": "guideline",
        "procedures": ["brto", "tips"],
        "matchPatterns": [r"37870298", r"10\.1097/HEP\.0000000000000647", r"AASLD.*Portal Hypertension"],
        "doi": "10.1097/HEP.0000000000000647",
        "expectedYear": "2024",
        "expectedTitleTokens": ["aasld practice guidance", "portal hypertension"],
    },
    {
        "id": "gwon_2013_parto",
        "shortTitle": "Gwon et al. (2013) — PARTO Primary Report (Radiology)",
        "kind": "cohort",
        "procedures": ["brto"],
        "matchPatterns": [r"23481167", r"23547467", r"10\.1148/radiol\.13122102", r"PARTO Primary Report"],
        "doi": "10.1148/radiol.13122102",
        "expectedYear": "2013",
        "expectedTitleTokens": ["vascular plug", "gelatin sponge"],
    },
    {
        "id": "paleti_2020_brto_meta",
        "shortTitle": "Paleti et al. (2020) — BRTO vs. TIPS Meta-Analysis (J Clin Gastroenterol)",
        "kind": "meta_analysis",
        "procedures": ["brto"],
        "matchPatterns": [r"31688366", r"31688195", r"10\.1097/MCG\.0000000000001275"],
        "doi": "10.1097/MCG.0000000000001275",
        "expectedYear": "2020",
        "expectedTitleTokens": ["balloon", "transjugular"],
    },
    {
        "id": "wang_2020_brto_meta",
        "shortTitle": "Wang et al. (2020) — BRTO vs. TIPS Meta-Analysis (Can J Gastroenterol Hepatol)",
        "kind": "meta_analysis",
        "procedures": ["brto"],
        "matchPatterns": [r"32104670", r"10\.1155/2020/5143013"],
        "doi": "10.1155/2020/5143013",
        "expectedYear": "2020",
        "expectedTitleTokens": ["tips versus brto", "gastric varices"],
    },
    {
        "id": "yu_2021_brto_meta",
        "shortTitle": "Yu et al. (2021) — BRTO vs. TIPS Meta-Analysis (J Clin Gastroenterol)",
        "kind": "meta_analysis",
        "procedures": ["brto"],
        "matchPatterns": [r"31876839", r"32341203", r"10\.1097/MCG\.0000000000001305"],
        "doi": "10.1097/MCG.0000000000001305",
        "expectedYear": "2021",
        "expectedTitleTokens": ["balloon-occluded retrograde transvenous obliteration", "transjugular intrahepatic"],
    },
    {
        "id": "saad_2012_brto_tvir",
        "shortTitle": "Saad (2012) — BRTO Technical & Anatomical Standards (Tech Vasc Interv Radiol)",
        "kind": "guideline",
        "procedures": ["brto"],
        "matchPatterns": [r"23021831", r"10\.1053/j\.tvir\.2012\.07\.003"],
        "doi": "10.1053/j.tvir.2012.07.003",
        "expectedYear": "2012",
        "expectedTitleTokens": ["retrograde transvenous obliteration"],
    },
    {
        "id": "saad_2013_brto_tvir",
        "shortTitle": "Saad (2013) — BRTO Technical & Anatomical Standards (Tech Vasc Interv Radiol)",
        "kind": "guideline",
        "procedures": ["brto"],
        "matchPatterns": [r"23830671", r"10\.1053/j\.tvir\.2013\.02\.003"],
        "doi": "10.1053/j.tvir.2013.02.003",
        "expectedYear": "2013",
        "expectedTitleTokens": ["transvenous obliteration"],
    },

    # --- cholecystostomy_spyglass ---
    {
        "id": "okamoto_2018_tg18",
        "shortTitle": "Okamoto et al. (2018) — Tokyo Guidelines 2018 (TG18) Acute Cholecystitis Flowchart",
        "kind": "guideline",
        "procedures": ["cholecystostomy_spyglass"],
        "matchPatterns": [r"Tokyo Guidelines 2018", r"Okamoto K"],
        "pubmedQuery": 'Tokyo Guidelines 2018 flowchart management acute cholecystitis Okamoto[Author] 2018[DP]',
        "expectedYear": "2018",
        "expectedTitleTokens": ["tokyo guidelines 2018", "acute cholecystitis"],
    },
    {
        "id": "pisano_2020_wses",
        "shortTitle": "Pisano et al. (2020) — WSES Guidelines for Acute Calculous Cholecystitis",
        "kind": "guideline",
        "procedures": ["cholecystostomy_spyglass"],
        "matchPatterns": [r"WSES 2020", r"Pisano M"],
        "pubmedQuery": '"World J Emerg Surg"[Journal] 2020[DP] 61[PG] Pisano[Author]',
        "expectedYear": "2020",
        "expectedTitleTokens": ["world society of emergency surgery", "cholecystitis"],
    },
    {
        "id": "loozen_2018_chocolate",
        "shortTitle": "Loozen et al. (2018) — CHOCOLATE Multicenter RCT (BMJ)",
        "kind": "rct",
        "procedures": ["cholecystostomy_spyglass"],
        "matchPatterns": [r"CHOCOLATE", r"10\.1136/bmj\.k3965", r"Loozen CS"],
        "doi": "10.1136/bmj.k3965",
        "expectedYear": "2018",
        "expectedTitleTokens": ["chocolate", "acute cholecystitis"],
    },

    # --- dips & tips ---
    {
        "id": "petersen_2001_dips",
        "shortTitle": "Petersen et al. (2001) — Initial IVUS-Guided DIPS Feasibility & Clinical Study (JVIR)",
        "kind": "cohort",
        "procedures": ["dips"],
        "matchPatterns": [r"11287535", r"Initial DIPS Feasibility"],
        "pubmedQuery": 'Intravascular US-guided direct intrahepatic portacaval shunt Petersen[Author] 2001[DP]',
        "expectedYear": "2001",
        "expectedTitleTokens": ["direct intrahepatic portacaval shunt", "swine"],
    },
    {
        "id": "petersen_2004_dips",
        "shortTitle": "Petersen & Binkert (2004) — DIPS Midterm Follow-Up (JVIR)",
        "kind": "cohort",
        "procedures": ["dips"],
        "matchPatterns": [r"15361560", r"DIPS Midterm Follow-Up"],
        "pubmedQuery": 'direct intrahepatic portacaval shunt midterm follow-up Petersen[Author] 2004[DP]',
        "expectedYear": "2004",
        "expectedTitleTokens": ["direct intrahepatic portacaval shunt", "midterm"],
    },
    {
        "id": "boike_2022_alta_tips",
        "shortTitle": "Boike et al. / ALTA (2022) — North American Practice-Based TIPS Recommendations (CGH)",
        "kind": "guideline",
        "procedures": ["dips", "tips"],
        "matchPatterns": [r"10\.1016/j\.cgh\.2021\.07\.018", r"Boike JR?", r"ALTA"],
        "doi": "10.1016/j.cgh.2021.07.018",
        "expectedYear": "2022",
        "expectedTitleTokens": ["transjugular intrahepatic portosystemic shunts", "portal hypertension"],
    },
    {
        "id": "garcia_pagan_2010_early_tips",
        "shortTitle": "García-Pagán et al. (2010) — Early TIPS RCT (NEJM)",
        "kind": "rct",
        "procedures": ["dips", "tips"],
        "matchPatterns": [r"20573925", r"10\.1056/NEJMoa0910102", r"Early use of TIPS"],
        "doi": "10.1056/NEJMoa0910102",
        "expectedYear": "2010",
        "expectedTitleTokens": ["early use of tips", "variceal bleeding"],
    },
    {
        "id": "bureau_2017_tips_ascites",
        "shortTitle": "Bureau et al. (2017) — Covered-Stent TIPS for Recurrent Ascites RCT (Gastroenterology)",
        "kind": "rct",
        "procedures": ["dips", "tips"],
        "matchPatterns": [r"10\.1053/j\.gastro\.2016\.09\.016", r"Bureau C", r"Covered-Stent TIPS for Recurrent Ascites"],
        "doi": "10.1053/j.gastro.2016.09.016",
        "expectedYear": "2017",
        "expectedTitleTokens": ["covered stents", "recurrent ascites"],
    },
    {
        "id": "biggins_2021_aasld_ascites",
        "shortTitle": "Biggins et al. (2021) — AASLD Ascites, SBP & HRS Practice Guidance (Hepatology)",
        "kind": "guideline",
        "procedures": ["tips"],
        "matchPatterns": [r"10\.1002/hep\.31884", r"Biggins SW"],
        "doi": "10.1002/hep.31884",
        "expectedYear": "2021",
        "expectedTitleTokens": ["ascites", "spontaneous bacterial peritonitis"],
    },
    {
        "id": "dariushnia_2016_sir_tips",
        "shortTitle": "Dariushnia et al. (2016) — SIR Quality Improvement Guidelines for TIPS (JVIR)",
        "kind": "guideline",
        "procedures": ["tips"],
        "matchPatterns": [r"26614596", r"10\.1016/j\.jvir\.2015\.09\.018", r"Dariushnia SR.*TIPS"],
        "doi": "10.1016/j.jvir.2015.09.018",
        "expectedYear": "2016",
        "expectedTitleTokens": ["quality improvement guidelines", "transjugular intrahepatic portosystemic"],
    },

    # --- endoavf ---
    {
        "id": "lok_2020_kdoqi",
        "shortTitle": "Lok et al. (2020) — KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update (AJKD)",
        "kind": "guideline",
        "procedures": ["endoavf"],
        "matchPatterns": [r"32778223", r"10\.1053/j\.ajkd\.2019\.12\.001", r"KDOQI Clinical Practice Guideline"],
        "doi": "10.1053/j.ajkd.2019.12.001",
        "expectedYear": "2020",
        "expectedTitleTokens": ["kdoqi clinical practice guideline", "vascular access"],
    },
    {
        "id": "hull_2018_ellipsys_pivotal",
        "shortTitle": "Hull et al. (2018) — Ellipsys US Pivotal Multicenter Trial (JVIR)",
        "kind": "cohort",
        "procedures": ["endoavf"],
        "matchPatterns": [r"29275056", r"10\.1016/j\.jvir\.2017\.10\.015", r"Ellipsys US Pivotal"],
        "doi": "10.1016/j.jvir.2017.10.015",
        "expectedYear": "2018",
        "expectedTitleTokens": ["pivotal multicenter trial", "percutaneous arteriovenous fistula"],
    },
    {
        "id": "hull_2022_ellipsys_5yr",
        "shortTitle": "Hull et al. (2022) — Ellipsys Pivotal Trial 5-Year Long-Term Results (JVIR)",
        "kind": "cohort",
        "procedures": ["endoavf"],
        "matchPatterns": [r"35659573", r"10\.1016/j\.jvir\.2022\.05\.016", r"5-Year Long-Term Results"],
        "doi": "10.1016/j.jvir.2022.05.016",
        "expectedYear": "2022",
        "expectedTitleTokens": ["long-term results", "percutaneous arteriovenous fistula"],
    },
    {
        "id": "lok_2017_neat_wavelinq",
        "shortTitle": "Lok et al. (2017) — Novel Endovascular Access Trial (NEAT / WavelinQ, AJKD)",
        "kind": "cohort",
        "procedures": ["endoavf"],
        "matchPatterns": [r"28624422", r"10\.1053/j\.ajkd\.2017\.03\.026", r"NEAT"],
        "doi": "10.1053/j.ajkd.2017.03.026",
        "expectedYear": "2017",
        "expectedTitleTokens": ["endovascular proximal forearm arteriovenous fistula", "neat"],
    },
    {
        "id": "mallios_2020_ellipsys",
        "shortTitle": "Mallios et al. (2020) — Midterm Ellipsys Outcomes & Maintenance Algorithm (J Vasc Surg)",
        "kind": "cohort",
        "procedures": ["endoavf"],
        "matchPatterns": [r"32276012", r"10\.1016/j\.jvs\.2020\.02\.048", r"Mallios"],
        "doi": "10.1016/j.jvs.2020.02.048",
        "expectedYear": "2020",
        "expectedTitleTokens": ["midterm results", "ellipsys"],
    },

    # --- frozen_shoulder_embolization ---
    {
        "id": "okuno_2014_shoulder_pilot",
        "shortTitle": "Okuno et al. (2014) — Adhesive Capsulitis Embolization Pilot Study (JSES)",
        "kind": "cohort",
        "procedures": ["frozen_shoulder_embolization"],
        "matchPatterns": [r"24618195", r"10\.1016/j\.jse\.2013\.12\.014", r"Okuno et al\. Pilot Study"],
        "doi": "10.1016/j.jse.2013.12.014",
        "expectedYear": "2014",
        "expectedTitleTokens": ["abnormal neovessels", "adhesive capsulitis"],
    },
    {
        "id": "okuno_2017_shoulder_cohort",
        "shortTitle": "Okuno et al. (2017) — Adhesive Capsulitis TAE Prospective Cohort (JVIR)",
        "kind": "cohort",
        "procedures": ["frozen_shoulder_embolization"],
        "matchPatterns": [r"28007330", r"10\.1016/j\.jvir\.2016\.09\.028", r"Okuno et al\. Prospective Cohort"],
        "doi": "10.1016/j.jvir.2016.09.028",
        "expectedYear": "2017",
        "expectedTitleTokens": ["transcatheter arterial embolization", "adhesive capsulitis"],
    },
    {
        "id": "fernandez_martinez_2021_shoulder",
        "shortTitle": "Fernández-Martínez et al. (2021) — Mid-Term TAE Results (CVIR)",
        "kind": "cohort",
        "procedures": ["frozen_shoulder_embolization"],
        "matchPatterns": [r"33135118", r"33130985", r"10\.1007/s00270-020-02682-4", r"Fernández-Martínez"],
        "doi": "10.1007/s00270-020-02682-4",
        "expectedYear": "2021",
        "expectedTitleTokens": ["mid-term results", "adhesive capsulitis"],
    },
    {
        "id": "bagla_2022_shoulder_ide",
        "shortTitle": "Bagla et al. (2022) — US IDE Adhesive Capsulitis Embolization Study (JVIR)",
        "kind": "cohort",
        "procedures": ["frozen_shoulder_embolization"],
        "matchPatterns": [r"34774930", r"10\.1016/j\.jvir\.2021\.10\.031", r"Bagla et al\. US Investigational"],
        "doi": "10.1016/j.jvir.2021.10.031",
        "expectedYear": "2022",
        "expectedTitleTokens": ["adhesive capsulitis embolization", "shoulder"],
    },
    {
        "id": "shoulder_tae_meta_2025",
        "shortTitle": "Systematic Review & Meta-Analysis of TAE for Adhesive Capsulitis (JVIR)",
        "kind": "meta_analysis",
        "procedures": ["frozen_shoulder_embolization"],
        "matchPatterns": [r"41161413", r"10\.1016/j\.jvir\.2025\.10\.027", r"Systematic Review, Meta-Analysis"],
        "doi": "10.1016/j.jvir.2025.10.027",
        "expectedTitleTokens": ["transarterial embolization", "adhesive capsulitis"],
    },

    # --- gae ---
    {
        "id": "ahmed_2026_sir_gae",
        "shortTitle": "Ahmed et al. (2026) — SIR Position Statement on GAE for Knee OA (JVIR)",
        "kind": "guideline",
        "procedures": ["gae"],
        "matchPatterns": [r"10\.1016/j\.jvir\.2026\.108803", r"SIR 2026 Position Statement"],
        "doi": "10.1016/j.jvir.2026.108803",
        "expectedTitleTokens": ["genicular artery embolization", "knee osteoarthritis"],
    },
    {
        "id": "bagla_2022_gae_rct",
        "shortTitle": "Bagla et al. (2022) — Multicenter Sham-Controlled GAE RCT (JVIR)",
        "kind": "rct",
        "procedures": ["gae"],
        "matchPatterns": [r"10\.1016/j\.jvir\.2021\.09\.019", r"Bagla Multicenter Sham-Controlled"],
        "doi": "10.1016/j.jvir.2021.09.019",
        "expectedYear": "2022",
        "expectedTitleTokens": ["genicular artery embolization", "sham"],
    },
    {
        "id": "little_2024_genesis_2yr",
        "shortTitle": "Little et al. (2024) — GENESIS Long-Term 2-Year Outcomes (CVIR)",
        "kind": "cohort",
        "procedures": ["gae"],
        "matchPatterns": [r"10\.1007/s00270-024-03752-7", r"GENESIS Long-Term"],
        "doi": "10.1007/s00270-024-03752-7",
        "expectedYear": "2024",
        "expectedTitleTokens": ["genesis", "permanent microspheres"],
    },
    {
        "id": "little_2021_genesis_interim",
        "shortTitle": "Little et al. (2021) — GENESIS Interim Analysis (CVIR)",
        "kind": "cohort",
        "procedures": ["gae"],
        "matchPatterns": [r"10\.1007/s00270-020-02764-3"],
        "doi": "10.1007/s00270-020-02764-3",
        "expectedYear": "2021",
        "expectedTitleTokens": ["genesis", "permanent microspheres"],
    },
    {
        "id": "padia_2021_gae_jbjs",
        "shortTitle": "Padia et al. (2021) — Prospective GAE Trial for Knee OA (JBJS Open Access)",
        "kind": "cohort",
        "procedures": ["gae"],
        "matchPatterns": [r"10\.2106/JBJS\.OA\.21\.00085", r"Padia"],
        "doi": "10.2106/JBJS.OA.21.00085",
        "expectedYear": "2021",
        "expectedTitleTokens": ["genicular artery embolization", "osteoarthritis"],
    },
    {
        "id": "cornman_homonoff_2021_hemarthrosis",
        "shortTitle": "Cornman-Homonoff et al. (2021) — GAE for Post-TKA Hemarthrosis (JVIR)",
        "kind": "cohort",
        "procedures": ["gae"],
        "matchPatterns": [r"10\.1016/j\.jvir\.2021\.04\.020", r"33961990", r"Cornman-Homonoff"],
        "doi": "10.1016/j.jvir.2021.04.020",
        "expectedYear": "2021",
        "expectedTitleTokens": ["hemarthrosis", "total knee arthroplasty"],
    },
    {
        "id": "hemarthrosis_jet_2023",
        "shortTitle": "Systematic Review of Embolization for Post-TKA Hemarthrosis (J Endovasc Ther)",
        "kind": "meta_analysis",
        "procedures": ["gae"],
        "matchPatterns": [r"10\.1177/15266028231157642"],
        "doi": "10.1177/15266028231157642",
        "expectedTitleTokens": ["hemarthrosis", "knee"],
    },
    {
        "id": "sundaram_2021_hemarthrosis",
        "shortTitle": "Sundaram et al. (2021) — Pooled Post-TKA Hemarthrosis Embolization Review (J Knee Surg)",
        "kind": "meta_analysis",
        "procedures": ["gae"],
        "matchPatterns": [r"31891962", r"Sundaram"],
        "pubmedQuery": '31891962[PMID]',
        "expectedTitleTokens": ["hemarthroses", "total knee arthroplasty"],
    },
    {
        "id": "landers_2023_gae_sham",
        "shortTitle": "Landers et al. (2023) — GAE Randomized Sham-Controlled Trial (Bone Jt Open)",
        "kind": "rct",
        "procedures": ["gae"],
        "matchPatterns": [r"37051829", r"Landers"],
        "pubmedQuery": '37051829[PMID]',
        "expectedYear": "2023",
        "expectedTitleTokens": ["genicular artery embolization", "knee"],
    },

    # --- hae ---
    {
        "id": "falsarella_2023_hae_rct",
        "shortTitle": "Falsarella et al. (2023) — HAE vs. Closed Hemorrhoidectomy RCT (JVIR)",
        "kind": "rct",
        "procedures": ["hae"],
        "matchPatterns": [r"Falsarella PM", r"Ferguson Technique"],
        "pubmedQuery": 'Embolization Superior Rectal Arteries Closed Hemorrhoidectomy Falsarella[Author] 2023[DP]',
        "expectedYear": "2023",
        "expectedTitleTokens": ["superior rectal arteries", "hemorrhoidectomy"],
    },
    {
        "id": "bagla_2023_hae_cohort",
        "shortTitle": "Bagla et al. (2023) — Outpatient HAE Outcomes Cohort (JVIR)",
        "kind": "cohort",
        "procedures": ["hae"],
        "matchPatterns": [r"10\.1016/j\.jvir\.2023\.01\.023", r"Bagla et al\. Large US"],
        "doi": "10.1016/j.jvir.2023.01.023",
        "expectedYear": "2023",
        "expectedTitleTokens": ["hemorrhoidal artery embolization", "outpatient"],
    },
    {
        "id": "nguyenhuy_2022_hae_meta",
        "shortTitle": "Nguyenhuy et al. (2022) — HAE Systematic Review & Meta-Analysis (CVIR)",
        "kind": "meta_analysis",
        "procedures": ["hae"],
        "matchPatterns": [r"10\.1007/s00270-022-03154-7", r"Nguyenhuy"],
        "doi": "10.1007/s00270-022-03154-7",
        "expectedYear": "2022",
        "expectedTitleTokens": ["rectal artery embolisation", "haemorrhoids"],
    },
    {
        "id": "tradi_2018_emborrhoid",
        "shortTitle": "Tradi et al. (2018) — Emborrhoid Prospective Results (JVIR)",
        "kind": "cohort",
        "procedures": ["hae"],
        "matchPatterns": [r"Tradi F", r"2018;29\(6\):884"],
        "pubmedQuery": 'Embolization Superior Rectal Arteries Hemorrhoidal Disease Tradi[Author] 2018[DP]',
        "expectedYear": "2018",
        "expectedTitleTokens": ["superior rectal arteries", "hemorrhoidal"],
    },
    {
        "id": "moussa_2020_emborrhoid",
        "shortTitle": "Moussa et al. (2020) — Mid-Term Superior Rectal Artery Embolization (CVIR)",
        "kind": "cohort",
        "procedures": ["hae"],
        "matchPatterns": [r"Moussa N", r"2020;43\(7\):1062"],
        "pubmedQuery": 'Mid-Term Results Superior Rectal Artery Embolization Moussa[Author] 2020[DP]',
        "expectedYear": "2020",
        "expectedTitleTokens": ["superior rectal artery", "hemorrhoidal"],
    },
    {
        "id": "hawkins_2024_ascrs_hemorrhoids",
        "shortTitle": "Hawkins et al. (2024) — ASCRS Hemorrhoids Clinical Practice Guideline (Dis Colon Rectum)",
        "kind": "guideline",
        "procedures": ["hae"],
        "matchPatterns": [r"10\.1097/DCR\.0000000000003276", r"Hawkins AT", r"ASCRS.*2024"],
        "doi": "10.1097/DCR.0000000000003276",
        "expectedYear": "2024",
        "expectedTitleTokens": ["american society of colon and rectal surgeons", "hemorrhoids"],
    },

    # --- pae ---
    {
        "id": "sandhu_2024_aua_bph",
        "shortTitle": "Sandhu et al. (2023/2024) — AUA BPH Guideline Amendment (J Urol)",
        "kind": "guideline",
        "procedures": ["pae"],
        "matchPatterns": [r"10\.1097/JU\.0000000000003698", r"AUA 2023 BPH Guideline"],
        "doi": "10.1097/JU.0000000000003698",
        "expectedYear": "2024",
        "expectedTitleTokens": ["benign prostatic hyperplasia", "aua guideline"],
        "societyUrls": [
            {"label": "AUA BPH Clinical Guideline (Free)", "url": "https://www.auanet.org/guidelines-and-quality/guidelines/benign-prostatic-hyperplasia-(bph)-guideline"}
        ],
    },
    {
        "id": "mcwilliams_2019_sir_pae",
        "shortTitle": "McWilliams et al. (2019) — SIR Multisociety Consensus Position Statement on PAE (JVIR)",
        "kind": "guideline",
        "procedures": ["pae"],
        "matchPatterns": [r"McWilliams JP", r"SIR Multisociety Consensus Position Statement"],
        "pubmedQuery": 'Society of Interventional Radiology Multisociety Consensus Position Statement Prostatic Artery Embolization McWilliams[Author] 2019[DP]',
        "expectedYear": "2019",
        "expectedTitleTokens": ["prostatic artery embolization", "benign prostatic hyperplasia"],
    },
    {
        "id": "sapoval_2023_partem",
        "shortTitle": "Sapoval et al. (2023) — PARTEM Phase 3 Superiority RCT (Lancet Reg Health Eur)",
        "kind": "rct",
        "procedures": ["pae"],
        "matchPatterns": [r"PARTEM", r"Sapoval M"],
        "pubmedQuery": 'PARTEM[Title] AND "prostatic artery embolisation"[Title] AND 2023[DP]',
        "expectedYear": "2023",
        "expectedTitleTokens": ["prostatic artery embolisation", "partem"],
    },
    {
        "id": "pisco_2020_pae_sham",
        "shortTitle": "Pisco et al. (2020) — PAE Sham-Controlled RCT (Eur Urol)",
        "kind": "rct",
        "procedures": ["pae"],
        "matchPatterns": [r"Pisco Sham-Controlled", r"Pisco JM"],
        "pubmedQuery": 'Randomised Clinical Trial Prostatic Artery Embolisation Sham Procedure Pisco[Author] 2020[DP]',
        "expectedYear": "2020",
        "expectedTitleTokens": ["prostatic artery embolisation", "sham"],
    },

    # --- pevd ---
    {
        "id": "chung_2003_pevd_rct",
        "shortTitle": "Chung & Huh (2003) — Comparative RCT for Pelvic Congestion Syndrome (Tohoku J Exp Med)",
        "kind": "rct",
        "procedures": ["pevd"],
        "matchPatterns": [r"Chung & Huh", r"Chung MH"],
        "pubmedQuery": 'Comparison treatments pelvic congestion syndrome Chung[Author] 2003[DP]',
        "expectedYear": "2003",
        "expectedTitleTokens": ["pelvic congestion syndrome"],
    },
    {
        "id": "guirola_2018_pevd_rct",
        "shortTitle": "Guirola et al. (2018) — Coils vs. Plugs Endovascular Embolization RCT (JVIR)",
        "kind": "rct",
        "procedures": ["pevd"],
        "matchPatterns": [r"10\.1016/j\.jvir\.2017\.09\.011", r"Guirola"],
        "doi": "10.1016/j.jvir.2017.09.011",
        "expectedYear": "2018",
        "expectedTitleTokens": ["pelvic congestion syndrome", "fibered platinum coils"],
    },
    {
        "id": "meissner_2021_svp",
        "shortTitle": "Meissner et al. (2021) — AVLS SVP Classification of Pelvic Venous Disorders (JVS-VL)",
        "kind": "classification",
        "procedures": ["pevd"],
        "matchPatterns": [r"10\.1016/j\.jvsv\.2020\.12\.084", r"SVP Classification", r"Meissner MH"],
        "doi": "10.1016/j.jvsv.2020.12.084",
        "expectedYear": "2021",
        "expectedTitleTokens": ["symptoms-varices-pathophysiology", "pelvic venous disorders"],
    },
    {
        "id": "gloviczki_2011_svs_avf",
        "shortTitle": "Gloviczki et al. (2011) — SVS / AVF Chronic Venous Disease Guidelines (J Vasc Surg)",
        "kind": "guideline",
        "procedures": ["pevd"],
        "matchPatterns": [r"Gloviczki P, Comerota AJ"],
        "pubmedQuery": 'care of patients with varicose veins associated chronic venous diseases Gloviczki[Author] 2011[DP]',
        "expectedYear": "2011",
        "expectedTitleTokens": ["varicose veins", "chronic venous diseases"],
    },
    {
        "id": "khilnani_2019_sir_pevd",
        "shortTitle": "Khilnani et al. (2019) — SIR Multidisciplinary Consensus on Pelvic Venous Disorders (JVIR)",
        "kind": "guideline",
        "procedures": ["pevd"],
        "matchPatterns": [r"10\.1016/j\.jvir\.2018\.10\.008", r"Khilnani NM"],
        "doi": "10.1016/j.jvir.2018.10.008",
        "expectedYear": "2019",
        "expectedTitleTokens": ["pelvic venous disorders in women"],
    },
    {
        "id": "de_maeseneer_2022_esvs",
        "shortTitle": "De Maeseneer et al. (2022) — ESVS Chronic Venous Disease Guidelines (EJVES)",
        "kind": "guideline",
        "procedures": ["pevd"],
        "matchPatterns": [r"De Maeseneer MG", r"ESVS 2022"],
        "pubmedQuery": 'European Society for Vascular Surgery ESVS 2022 Clinical Practice Guidelines Chronic Venous Disease De Maeseneer[Author]',
        "expectedYear": "2022",
        "expectedTitleTokens": ["chronic venous disease", "2022"],
    },

    # --- renal_cryoablation ---
    {
        "id": "campbell_2021_aua_renal_1",
        "shortTitle": "Campbell et al. (2021) — AUA Renal Mass & Localized Renal Cancer Guideline Part I (J Urol)",
        "kind": "guideline",
        "procedures": ["renal_cryoablation"],
        "matchPatterns": [r"10\.1097/JU\.0000000000001911", r"AUA 2021 Renal Mass"],
        "doi": "10.1097/JU.0000000000001911",
        "expectedYear": "2021",
        "expectedTitleTokens": ["renal mass and localized renal cancer", "part i"],
        "societyUrls": [
            {"label": "AUA Renal Mass Guideline (Free)", "url": "https://www.auanet.org/guidelines-and-quality/guidelines/renal-mass-and-localized-renal-cancer-evaluation-management-and-follow-up"}
        ],
    },
    {
        "id": "campbell_2021_aua_renal_2",
        "shortTitle": "Campbell et al. (2021) — AUA Renal Mass & Localized Renal Cancer Guideline Part II (J Urol)",
        "kind": "guideline",
        "procedures": ["renal_cryoablation"],
        "matchPatterns": [r"10\.1097/JU\.0000000000001912", r"Companion Part II"],
        "doi": "10.1097/JU.0000000000001912",
        "expectedYear": "2021",
        "expectedTitleTokens": ["renal mass and localized renal cancer", "part ii"],
    },
    {
        "id": "nccn_kidney_portal",
        "shortTitle": "NCCN Clinical Practice Guidelines in Oncology: Kidney Cancer (Official Portal)",
        "kind": "guideline",
        "procedures": ["renal_cryoablation"],
        "matchPatterns": [r"NCCN Clinical Practice Guidelines in Oncology: Kidney Cancer"],
        "manualUrl": "https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1440",
        "manualLinkLabel": "NCCN Kidney Cancer Guidelines",
        "accessStatusOverride": "free_registration",
        "whereToObtainOverride": "Free full PDF available at NCCN.org with a free NCCN clinician/patient registration account.",
        "manualSummary": "Authoritative NCCN oncology guideline establishing thermal ablation (cryoablation/RFA) as an accepted primary management option for clinical T1a (≤ 4 cm) renal masses in appropriately selected and non-surgical candidates.",
    },
    {
        "id": "motzer_2024_nccn_insights",
        "shortTitle": "Motzer et al. (2024) — NCCN Guidelines Insights: Kidney Cancer v2.2024 (JNCCN)",
        "kind": "guideline",
        "procedures": ["renal_cryoablation"],
        "matchPatterns": [r"Motzer RJ.*2024", r"Version 2\.2024"],
        "pubmedQuery": '"J Natl Compr Canc Netw"[Journal] 2024[DP] "Kidney Cancer" Motzer[Author]',
        "expectedYear": "2024",
        "expectedTitleTokens": ["kidney cancer"],
    },
    {
        "id": "motzer_2022_nccn_insights",
        "shortTitle": "Motzer et al. (2022) — NCCN Guidelines Insights: Kidney Cancer v3.2022 (JNCCN)",
        "kind": "guideline",
        "procedures": ["renal_cryoablation"],
        "matchPatterns": [r"Version 3\.2022", r"2022;20\(1\):71"],
        "pubmedQuery": '"J Natl Compr Canc Netw"[Journal] 2022[DP] "Kidney Cancer" Motzer[Author]',
        "expectedYear": "2022",
        "expectedTitleTokens": ["kidney cancer"],
    },
    {
        "id": "morris_2020_sir_renal",
        "shortTitle": "Morris et al. (2020) — SIR Position Statement on Percutaneous Renal Ablation (JVIR)",
        "kind": "guideline",
        "procedures": ["renal_cryoablation"],
        "matchPatterns": [r"Morris CS", r"31917025"],
        "pubmedQuery": 'Society of Interventional Radiology Position Statement Percutaneous Ablation Renal Cell Carcinoma Morris[Author] 2020[DP]',
        "expectedYear": "2020",
        "expectedTitleTokens": ["percutaneous ablation", "renal cell carcinoma"],
    },
    {
        "id": "gunn_2020_sir_renal_qi",
        "shortTitle": "Gunn et al. (2020) — SIR Quality Improvement Standards for Percutaneous Renal Ablation (JVIR)",
        "kind": "guideline",
        "procedures": ["renal_cryoablation"],
        "matchPatterns": [r"Gunn AJ", r"31917026"],
        "pubmedQuery": 'Quality Improvement Percutaneous Ablation Renal Cell Carcinoma Gunn[Author] 2020[DP]',
        "expectedYear": "2020",
        "expectedTitleTokens": ["renal"],
    },
    {
        "id": "andrews_2019_mayo_renal",
        "shortTitle": "Andrews et al. (2019) — Mayo Clinic cT1 Renal Mass Cohort Study (Eur Urol)",
        "kind": "cohort",
        "procedures": ["renal_cryoablation"],
        "matchPatterns": [r"10\.1016/j\.eururo\.2019\.04\.026", r"Andrews JR"],
        "doi": "10.1016/j.eururo.2019.04.026",
        "expectedYear": "2019",
        "expectedTitleTokens": ["partial nephrectomy", "percutaneous ablation"],
    },

    # --- ufe ---
    {
        "id": "acog_pb228_2021",
        "shortTitle": "ACOG Practice Bulletin No. 228 (2021) — Management of Symptomatic Uterine Leiomyomas",
        "kind": "guideline",
        "procedures": ["ufe"],
        "matchPatterns": [r"ACOG Practice Bulletin No\. 228", r"137\(6\):e100"],
        "pubmedQuery": 'Management of Symptomatic Uterine Leiomyomas ACOG Practice Bulletin 228 2021[DP]',
        "expectedYear": "2021",
        "expectedTitleTokens": ["symptomatic uterine leiomyomas", "228"],
        "paywallHint": "Free PubMed abstract available inline and via PubMed. Full text requires ACOG member login, Obstet Gynecol subscription, or institutional library access.",
    },
    {
        "id": "dariushnia_2014_sir_ufe",
        "shortTitle": "Dariushnia et al. (2014) — SIR Quality Improvement Guidelines for UFE (JVIR)",
        "kind": "guideline",
        "procedures": ["ufe"],
        "matchPatterns": [r"SIR Quality Improvement Guidelines for UFE", r"Dariushnia SR, Nikolic B"],
        "pubmedQuery": 'Quality Improvement Guidelines Uterine Artery Embolization Symptomatic Leiomyomata Dariushnia[Author] 2014[DP]',
        "expectedYear": "2014",
        "expectedTitleTokens": ["uterine artery embolization", "leiomyomata"],
    },
    {
        "id": "manyonda_2020_femme",
        "shortTitle": "Manyonda et al. (2020) — FEMME Multicenter RCT (NEJM)",
        "kind": "rct",
        "procedures": ["ufe"],
        "matchPatterns": [r"FEMME Multicenter RCT", r"Manyonda I"],
        "pubmedQuery": '"N Engl J Med"[Journal] 2020[DP] Manyonda[Author] fibroids',
        "expectedYear": "2020",
        "expectedTitleTokens": ["myomectomy", "uterine fibroids"],
    },
    {
        "id": "debruijn_2016_emmy_10yr",
        "shortTitle": "de Bruijn et al. (2016) — EMMY Trial 10-Year Randomized Outcomes (AJOG)",
        "kind": "rct",
        "procedures": ["ufe"],
        "matchPatterns": [r"EMMY", r"de Bruijn AM, Ankum WM"],
        "pubmedQuery": '10-year outcomes randomized EMMY trial de Bruijn[Author] 2016[DP]',
        "expectedYear": "2016",
        "expectedTitleTokens": ["emmy", "10-year"],
    },
    {
        "id": "edwards_2007_rest",
        "shortTitle": "Edwards et al. (2007) — REST Multicenter RCT (NEJM)",
        "kind": "rct",
        "procedures": ["ufe"],
        "matchPatterns": [r"REST.*RCT", r"Edwards RD"],
        "pubmedQuery": 'Uterine-artery embolization versus surgery symptomatic uterine fibroids Edwards[Author] 2007[DP]',
        "expectedYear": "2007",
        "expectedTitleTokens": ["uterine-artery embolization", "surgery"],
    },
    {
        "id": "debruijn_2017_adenomyosis",
        "shortTitle": "de Bruijn et al. (2017) — UAE for Adenomyosis Meta-Analysis (JVIR)",
        "kind": "meta_analysis",
        "procedures": ["ufe"],
        "matchPatterns": [r"Adenomyosis", r"de Bruijn AM, Smink M"],
        "pubmedQuery": 'Uterine Artery Embolization Treatment of Adenomyosis Systematic Review de Bruijn[Author] 2017[DP]',
        "expectedYear": "2017",
        "expectedTitleTokens": ["adenomyosis", "systematic review"],
    },

    # --- venous_insufficiency ---
    {
        "id": "gohel_2018_evra",
        "shortTitle": "Gohel et al. (2018) — EVRA Early Endovenous Ablation RCT (NEJM)",
        "kind": "rct",
        "procedures": ["venous_insufficiency"],
        "matchPatterns": [r"10\.1056/NEJMoa1801214", r"EVRA Randomized Controlled Trial"],
        "doi": "10.1056/NEJMoa1801214",
        "expectedYear": "2018",
        "expectedTitleTokens": ["early endovenous ablation", "venous ulceration"],
    },
    {
        "id": "gloviczki_2023_svs_part1",
        "shortTitle": "Gloviczki et al. (2023) — SVS/AVF/AVLS Varicose Veins Guidelines Part I (JVS-VL)",
        "kind": "guideline",
        "procedures": ["venous_insufficiency"],
        "matchPatterns": [r"10\.1016/j\.jvsv\.2022\.09\.004", r"SVS / AVF / AVLS Clinical Practice Guidelines"],
        "doi": "10.1016/j.jvsv.2022.09.004",
        "expectedYear": "2023",
        "expectedTitleTokens": ["varicose veins", "part i"],
    },
    {
        "id": "gloviczki_2024_svs_part2",
        "shortTitle": "Gloviczki et al. (2024) — SVS/AVF/AVLS Varicose Veins Guidelines Part II (JVS-VL)",
        "kind": "guideline",
        "procedures": ["venous_insufficiency"],
        "matchPatterns": [r"10\.1016/j\.jvsv\.2023\.08\.011", r"Part II"],
        "doi": "10.1016/j.jvsv.2023.08.011",
        "expectedYear": "2024",
        "expectedTitleTokens": ["varicose veins", "part ii"],
    },
    {
        "id": "lurie_2020_ceap",
        "shortTitle": "Lurie et al. (2020) — 2020 Update of the CEAP Classification System (JVS-VL)",
        "kind": "classification",
        "procedures": ["venous_insufficiency"],
        "matchPatterns": [r"CEAP Classification System", r"Lurie F"],
        "pubmedQuery": '2020 update CEAP classification system reporting standards Lurie[Author]',
        "expectedYear": "2020",
        "expectedTitleTokens": ["ceap classification"],
    },

    # --- vertebral_augmentation ---
    {
        "id": "clark_2016_vapour",
        "shortTitle": "Clark et al. (2016) — VAPOUR Placebo-Controlled RCT (Lancet)",
        "kind": "rct",
        "procedures": ["vertebral_augmentation"],
        "matchPatterns": [r"VAPOUR", r"Clark W", r"27544377"],
        "pubmedQuery": 'Safety efficacy vertebroplasty acute painful osteoporotic fractures VAPOUR Clark[Author] 2016[DP]',
        "expectedYear": "2016",
        "expectedTitleTokens": ["vapour", "vertebroplasty"],
    },
    {
        "id": "wardlaw_2009_free",
        "shortTitle": "Wardlaw et al. (2009) — FREE Balloon Kyphoplasty RCT (Lancet)",
        "kind": "rct",
        "procedures": ["vertebral_augmentation"],
        "matchPatterns": [r"FREE Multicenter Randomized", r"Wardlaw D"],
        "pubmedQuery": 'Efficacy safety balloon kyphoplasty non-surgical care vertebral compression fracture FREE Wardlaw[Author] 2009[DP]',
        "expectedYear": "2009",
        "expectedTitleTokens": ["balloon kyphoplasty", "free"],
    },
    {
        "id": "berenson_2011_cafe",
        "shortTitle": "Berenson et al. (2011) — CAFE Cancer VCF Balloon Kyphoplasty RCT (Lancet Oncol)",
        "kind": "rct",
        "procedures": ["vertebral_augmentation"],
        "matchPatterns": [r"CAFE", r"Berenson J"],
        "pubmedQuery": 'Balloon kyphoplasty non-surgical fracture management painful vertebral body compression fractures cancer Berenson[Author] 2011[DP]',
        "expectedYear": "2011",
        "expectedTitleTokens": ["balloon kyphoplasty", "cancer"],
    },
    {
        "id": "beall_2019_evolve",
        "shortTitle": "Beall et al. (2019) — EVOLVE Multicenter Prospective Kyphoplasty Trial (Neurosurgery)",
        "kind": "cohort",
        "procedures": ["vertebral_augmentation"],
        "matchPatterns": [r"EVOLVE", r"Beall DP", r"29547939"],
        "pubmedQuery": 'Prospective multicenter evaluation outcomes quality of life balloon kyphoplasty EVOLVE Beall[Author]',
        "expectedYear": "2019",
        "expectedTitleTokens": ["evolve", "balloon kyphoplasty"],
    },
    {
        "id": "barr_2014_sir_vcf",
        "shortTitle": "Barr et al. (2014) — Multisociety Position Statement on Percutaneous Vertebral Augmentation (JVIR)",
        "kind": "guideline",
        "procedures": ["vertebral_augmentation"],
        "matchPatterns": [r"Barr JD", r"Position statement on percutaneous vertebral augmentation"],
        "pubmedQuery": 'Position statement percutaneous vertebral augmentation Barr[Author] 2014[DP]',
        "expectedYear": "2014",
        "expectedTitleTokens": ["percutaneous vertebral augmentation"],
    },
    {
        "id": "khan_2023_acr_vcf",
        "shortTitle": "Khan et al. (2023) — ACR Appropriateness Criteria: Vertebral Compression Fractures (JACR)",
        "kind": "guideline",
        "procedures": ["vertebral_augmentation"],
        "matchPatterns": [r"Khan MA", r"ACR Appropriateness Criteria"],
        "pubmedQuery": 'ACR Appropriateness Criteria Management of Vertebral Compression Fractures 2022 Update Khan[Author]',
        "expectedYear": "2023",
        "expectedTitleTokens": ["vertebral compression fractures", "2022 update"],
        "societyUrls": [
            {"label": "ACR Appropriateness Criteria Portal (Free)", "url": "https://acsearch.acr.org/list"}
        ],
    },

    # --- y90 ---
    {
        "id": "salem_2021_legacy",
        "shortTitle": "Salem et al. (2021) — LEGACY Study for Solitary Unresectable HCC (Hepatology)",
        "kind": "cohort",
        "procedures": ["y90"],
        "matchPatterns": [r"10\.1002/hep\.31819", r"LEGACY Study"],
        "doi": "10.1002/hep.31819",
        "expectedYear": "2021",
        "expectedTitleTokens": ["legacy", "yttrium-90"],
    },
    {
        "id": "garin_2021_dosisphere01",
        "shortTitle": "Garin et al. (2021) — DOSISPHERE-01 Phase 2 Personalized Dosimetry RCT (Lancet Gastroenterol Hepatol)",
        "kind": "rct",
        "procedures": ["y90"],
        "matchPatterns": [r"10\.1016/S2468-1253\(20\)30290-9", r"DOSISPHERE-01"],
        "doi": "10.1016/S2468-1253(20)30290-9",
        "expectedYear": "2021",
        "expectedTitleTokens": ["dosisphere-01", "dosimetry"],
    },
    {
        "id": "mulcahy_2021_epoch",
        "shortTitle": "Mulcahy et al. (2021) — EPOCH Phase 3 mCRC RCT (J Clin Oncol)",
        "kind": "rct",
        "procedures": ["y90"],
        "matchPatterns": [r"10\.1200/JCO\.21\.01839", r"34541864", r"EPOCH Phase 3"],
        "doi": "10.1200/JCO.21.01839",
        "expectedYear": "2021",
        "expectedTitleTokens": ["colorectal liver metastases", "phase iii"],
    },
    {
        "id": "edeline_2020_misphec",
        "shortTitle": "Edeline et al. (2020) — MISPHEC Phase 2 Unresectable iCCA Trial (JAMA Oncol)",
        "kind": "cohort",
        "procedures": ["y90"],
        "matchPatterns": [r"10\.1001/jamaoncol\.2019\.3702", r"MISPHEC"],
        "doi": "10.1001/jamaoncol.2019.3702",
        "expectedYear": "2020",
        "expectedTitleTokens": ["first-line treatment", "intrahepatic cholangiocarcinoma"],
    },
    {
        "id": "fda_pma_therasphere_p200029",
        "shortTitle": "FDA PMA P200029 — TheraSphere Y-90 Glass Microspheres (HCC)",
        "kind": "fda_pma",
        "procedures": ["y90"],
        "matchPatterns": [r"P200029", r"MISPHEC"],
        "fdaType": "pma",
        "pmaNumber": "P200029",
    },
    {
        "id": "fda_pma_sirspheres_p990065",
        "shortTitle": "FDA PMA P990065 — SIR-Spheres Y-90 Resin Microspheres (mCRC / HCC)",
        "kind": "fda_pma",
        "procedures": ["y90"],
        "matchPatterns": [r"P990065", r"MISPHEC"],
        "fdaType": "pma",
        "pmaNumber": "P990065",
    },
]


def build_ssl_context() -> ssl.SSLContext:
    for ca_path in ("/etc/ssl/cert.pem", "/etc/ssl/certs/ca-certificates.crt"):
        if Path(ca_path).exists():
            return ssl.create_default_context(cafile=ca_path)
    return ssl.create_default_context()


SSL_CTX = build_ssl_context()


def http_get_json(url: str, timeout: int = 12) -> dict | list | None:
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
                return json.loads(resp.read().decode("utf-8", errors="replace"))
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 2:
                time.sleep(1.5 * (attempt + 1))
                continue
            raise


def http_get_text(url: str, timeout: int = 18) -> str:
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
                return resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 2:
                time.sleep(1.5 * (attempt + 1))
                continue
            raise


def check_url_live(url: str, timeout: int = 6) -> tuple[bool, int | str]:
    """Return (ok, status_code_or_error). Treats 200-399 as ok."""
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(
                url,
                method=method,
                headers={"User-Agent": USER_AGENT, "Accept": "text/html,application/pdf,*/*"},
            )
            with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as resp:
                code = resp.getcode() or 200
                if 200 <= code < 400:
                    return True, code
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (403, 405):
                continue
            return False, e.code
        except Exception as e:
            if method == "HEAD":
                continue
            return False, str(e)
    return False, "unknown"


def verify_crossref_doi(doi: str, expected_tokens: list[str] | None = None) -> tuple[bool, str | None]:
    try:
        url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}"
        data = http_get_json(url)
        msg = data.get("message", {}) if isinstance(data, dict) else {}
        titles = msg.get("title") or []
        title = titles[0] if titles else ""
        if expected_tokens:
            low = title.lower()
            if not any(tok.lower() in low for tok in expected_tokens):
                return False, title
        return True, title
    except Exception:
        return False, None


def pubmed_esearch(term: str) -> list[str]:
    q = urllib.parse.urlencode({"db": "pubmed", "term": term, "retmode": "json", "retmax": "5"})
    data = http_get_json(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?{q}")
    return (data or {}).get("esearchresult", {}).get("idlist", [])


def pubmed_efetch_batch(pmids: list[str]) -> dict[str, dict]:
    if not pmids:
        return {}
    q = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(pmids), "retmode": "xml"})
    xml_txt = http_get_text(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?{q}")
    root = ET.fromstring(xml_txt)
    results = {}
    for art in root.findall(".//PubmedArticle"):
        pmid_el = art.find(".//MedlineCitation/PMID")
        if pmid_el is None or not pmid_el.text:
            continue
        pmid = pmid_el.text.strip()
        title_el = art.find(".//Article/ArticleTitle")
        title = "".join(title_el.itertext()).strip() if title_el is not None else ""

        journal_el = art.find(".//Article/Journal/ISOAbbreviation")
        if journal_el is None or not journal_el.text:
            journal_el = art.find(".//MedlineCitation/MedlineJournalInfo/MedlineTA")
        if journal_el is None or not journal_el.text:
            journal_el = art.find(".//Article/Journal/Title")
        journal = journal_el.text.strip() if journal_el is not None and journal_el.text else ""
        year_el = art.find(".//Article/Journal/JournalIssue/PubDate/Year")
        if year_el is None or not year_el.text:
            year_el = art.find(".//Article/Journal/JournalIssue/PubDate/MedlineDate")
        year_m = re.search(r"(19|20)\d{2}", year_el.text) if (year_el is not None and year_el.text) else None
        year = year_m.group(0) if year_m else ""

        vol_el = art.find(".//Article/Journal/JournalIssue/Volume")
        issue_el = art.find(".//Article/Journal/JournalIssue/Issue")
        pages_el = art.find(".//Article/Pagination/MedlinePgn")
        vol = vol_el.text.strip() if vol_el is not None and vol_el.text else ""
        issue = issue_el.text.strip() if issue_el is not None and issue_el.text else ""
        pages = pages_el.text.strip() if pages_el is not None and pages_el.text else ""

        authors = []
        for au in art.findall(".//Article/AuthorList/Author"):
            ln = au.find("LastName")
            ini = au.find("Initials")
            cn = au.find("CollectiveName")
            if ln is not None and ln.text:
                authors.append(f"{ln.text.strip()} {ini.text.strip() if ini is not None and ini.text else ''}".strip())
            elif cn is not None and cn.text:
                authors.append(cn.text.strip())
        if len(authors) > 3:
            author_str = ", ".join(authors[:3]) + ", et al."
        else:
            author_str = ", ".join(authors)

        pmcid = None
        doi = None
        for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
            idtype = aid.attrib.get("IdType", "")
            val = (aid.text or "").strip()
            if idtype == "pmc" and val.startswith("PMC"):
                pmcid = val
            elif idtype == "doi" and val:
                doi = val

        abs_parts = []
        for abst in art.findall(".//Article/Abstract/AbstractText"):
            txt = "".join(abst.itertext()).strip()
            if not txt:
                continue
            label = abst.attrib.get("Label", "").strip()
            if label:
                abs_parts.append(f"{label}: {txt}")
            else:
                abs_parts.append(txt)
        abstract_text = "\n\n".join(abs_parts)

        cit_loc = f"{journal}. {year}"
        if vol:
            cit_loc += f";{vol}"
            if issue:
                cit_loc += f"({issue})"
        if pages:
            cit_loc += f":{pages}"
        if author_str and not author_str.endswith("."):
            author_str += "."
        full_citation = f"{author_str} {title} {cit_loc}." if author_str else f"{title} {cit_loc}."

        results[pmid] = {
            "pmid": pmid,
            "pmcid": pmcid,
            "doi": doi,
            "title": title,
            "journal": journal,
            "year": year,
            "fullCitation": full_citation,
            "abstractText": abstract_text,
        }
    return results


def fetch_europepmc_oa(pmid: str | None, doi: str | None) -> list[dict]:
    """Query Europe PMC for free OA full-text URLs."""
    links = []
    q_str = f"EXT_ID:{pmid}" if pmid else (f'DOI:"{doi}"' if doi else None)
    if not q_str:
        return links
    try:
        url = (
            "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
            + urllib.parse.urlencode({"query": q_str, "format": "json", "resultType": "core"})
        )
        data = http_get_json(url)
        res_list = data.get("resultList", {}).get("result", [])
        if not res_list:
            return links
        rec = res_list[0]
        if rec.get("pmcid"):
            pmc_url = f"https://pmc.ncbi.nlm.nih.gov/articles/{rec['pmcid']}/"
            links.append({"label": f"PMC Free Full Text ({rec['pmcid']})", "url": pmc_url, "kind": "pmc"})
        for ft in rec.get("fullTextUrlList", {}).get("fullTextUrl", []):
            u = ft.get("url", "")
            avail = ft.get("availabilityCode", "")
            style = ft.get("documentStyle", "")
            if u.startswith("https://") and avail in ("OA", "F") and "europepmc.org" not in u:
                lbl = f"Open Access ({style.upper()})" if style else "Open Access Full Text"
                links.append({"label": lbl, "url": u, "kind": "oa"})
    except Exception:
        pass
    return links


def fetch_unpaywall_oa(doi: str) -> list[dict]:
    links = []
    try:
        url = f"https://api.unpaywall.org/v2/{urllib.parse.quote(doi, safe='')}?email=ir-policy-viewer@example.org"
        data = http_get_json(url)
        if not data or not data.get("is_oa"):
            return links
        best = data.get("best_oa_location") or {}
        for key, lbl in [("url_for_pdf", "Open Access PDF"), ("url_for_landing_page", "Open Access Full Text (Publisher)")]:
            u = best.get(key)
            if u and u.startswith("https://"):
                links.append({"label": lbl, "url": u, "kind": "oa"})
    except Exception:
        pass
    return links


def resolve_clinical_trial(entry: dict) -> dict:
    nct = entry["nct"]
    api_url = f"https://clinicaltrials.gov/api/v2/studies/{nct}"
    data = http_get_json(api_url)
    proto = data.get("protocolSection", {})
    ident = proto.get("identificationModule", {})
    status = proto.get("statusModule", {})
    desc = proto.get("descriptionModule", {})
    title = ident.get("officialTitle") or ident.get("briefTitle") or nct
    overall_status = status.get("overallStatus", "")
    brief_sum = (desc.get("briefSummary") or "").strip()
    study_url = f"https://clinicaltrials.gov/study/{nct}"
    ok, st = check_url_live(study_url)
    if not ok:
        raise RuntimeError(f"ClinicalTrials.gov URL unreachable for {nct}: {st}")
    return {
        "id": entry["id"],
        "shortTitle": entry["shortTitle"],
        "kind": entry["kind"],
        "procedures": entry["procedures"],
        "matchPatterns": entry["matchPatterns"],
        "nct": nct,
        "fullCitation": f"{title} (ClinicalTrials.gov: {nct}; Status: {overall_status}).",
        "accessStatus": "free_full_text",
        "primaryUrl": study_url,
        "links": [
            {"label": f"ClinicalTrials.gov ({nct})", "url": study_url, "isPrimary": True},
        ],
        "whereToObtain": f"Completely free public trial registry record and protocol summary at ClinicalTrials.gov ({nct}).",
        "abstractText": brief_sum,
        "abstractSource": f"ClinicalTrials.gov API v2 ({nct})",
        "verifiedDate": dt.date.today().isoformat(),
    }


def resolve_fda_entry(entry: dict) -> dict:
    if entry["fdaType"] == "510k":
        q = urllib.parse.urlencode({"search": f'applicant:"{entry["fdaApplicantQuery"]}"', "limit": "10"})
        data = http_get_json(f"https://api.fda.gov/device/510k.json?{q}")
        results = data.get("results", [])
        if not results:
            raise RuntimeError(f"No openFDA 510(k) records found for {entry['fdaApplicantQuery']}")
        # Pick matching Aliya record or most recent cleared device
        chosen = None
        for r in results:
            if entry["fdaDeviceNameHint"].lower() in (r.get("device_name") or "").lower():
                chosen = r
                break
        if not chosen:
            chosen = sorted(results, key=lambda r: r.get("decision_date", ""), reverse=True)[0]
        knum = chosen["k_number"]
        dev_name = (chosen.get("device_name") or "Galvanize Aliya System").replace("\u0099", "™")
        applicant = (chosen.get("applicant") or "Galvanize Therapeutics").replace("\u0099", "™")
        dec_date = chosen.get("decision_date", "")
        stmt = (chosen.get("statement_or_summary") or "").strip().replace("\u0099", "™")
        fda_url = f"https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID={knum}"
        ok, st = check_url_live(fda_url)
        if not ok:
            raise RuntimeError(f"FDA 510(k) URL failed for {knum}: {st}")
        all_k = ", ".join(sorted({r["k_number"] for r in results if "aliya" in (r.get("device_name") or "").lower()} or {knum}))
        summary = (
            f"FDA 510(k) Clearance {knum} ({dev_name}; Applicant: {applicant}; Decision Date: {dec_date}). "
            f"Related Aliya 510(k) records: {all_k}."
        )
        if stmt and stmt.lower() not in ("summary", "statement"):
            summary += f"\n\n{stmt}"
        return {
            "id": entry["id"],
            "shortTitle": entry["shortTitle"],
            "kind": entry["kind"],
            "procedures": entry["procedures"],
            "matchPatterns": entry["matchPatterns"],
            "fdaId": knum,
            "fullCitation": f"U.S. FDA 510(k) Premarket Notification {knum}: {dev_name} ({applicant}, cleared {dec_date}).",
            "accessStatus": "free_full_text",
            "primaryUrl": fda_url,
            "links": [{"label": f"FDA 510(k) Database ({knum})", "url": fda_url, "isPrimary": True}],
            "whereToObtain": f"Publicly available U.S. FDA 510(k) summary and clearance record ({knum}) at accessdata.fda.gov.",
            "abstractText": summary,
            "abstractSource": f"openFDA 510(k) Database ({knum})",
            "verifiedDate": dt.date.today().isoformat(),
        }
    else:
        pma_num = entry["pmaNumber"]
        q = urllib.parse.urlencode({"search": f'pma_number:"{pma_num}"', "limit": "5"})
        data = http_get_json(f"https://api.fda.gov/device/pma.json?{q}")
        results = data.get("results", [])
        if not results:
            raise RuntimeError(f"No openFDA PMA record found for {pma_num}")
        # Prefer original PMA (no supplement or lowest supplement)
        orig = sorted(results, key=lambda r: (len(r.get("supplement_number") or ""), r.get("decision_date") or ""))[0]
        trade = orig.get("trade_name") or pma_num
        applicant = orig.get("applicant") or ""
        dec_date = orig.get("decision_date") or ""
        ao_stmt = (orig.get("ao_statement") or "").strip()
        fda_url = f"https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id={pma_num}"
        ok, st = check_url_live(fda_url)
        if not ok:
            raise RuntimeError(f"FDA PMA URL failed for {pma_num}: {st}")
        summary = f"FDA PMA {pma_num} — {trade} ({applicant}, decision {dec_date})."
        if ao_stmt:
            summary += f"\n\nAPPROVED INDICATION / SUMMARY:\n{ao_stmt}"
        return {
            "id": entry["id"],
            "shortTitle": entry["shortTitle"],
            "kind": entry["kind"],
            "procedures": entry["procedures"],
            "matchPatterns": entry["matchPatterns"],
            "fdaId": pma_num,
            "fullCitation": f"U.S. FDA Premarket Approval (PMA) {pma_num}: {trade} ({applicant}, {dec_date}).",
            "accessStatus": "free_full_text",
            "primaryUrl": fda_url,
            "links": [{"label": f"FDA PMA Database ({pma_num})", "url": fda_url, "isPrimary": True}],
            "whereToObtain": f"Publicly available U.S. FDA PMA approval order and Summary of Safety and Effectiveness Data ({pma_num}) at accessdata.fda.gov.",
            "abstractText": summary,
            "abstractSource": f"openFDA PMA Database ({pma_num})",
            "verifiedDate": dt.date.today().isoformat(),
        }


def resolve_manual_entry(entry: dict) -> dict:
    url = entry["manualUrl"]
    ok, st = check_url_live(url)
    if not ok:
        raise RuntimeError(f"Manual URL unreachable for {entry['id']}: {url} ({st})")
    return {
        "id": entry["id"],
        "shortTitle": entry["shortTitle"],
        "kind": entry["kind"],
        "procedures": entry["procedures"],
        "matchPatterns": entry["matchPatterns"],
        "fullCitation": entry["shortTitle"],
        "accessStatus": entry["accessStatusOverride"],
        "primaryUrl": url,
        "links": [{"label": entry["manualLinkLabel"], "url": url, "isPrimary": True}],
        "whereToObtain": entry["whereToObtainOverride"],
        "abstractText": entry["manualSummary"],
        "abstractSource": "Official Guideline Portal Summary",
        "verifiedDate": dt.date.today().isoformat(),
    }


def matches_expected(rec: dict, entry: dict) -> bool:
    title_low = re.sub(r"\s+", " ", (rec.get("title") or "").lower()).strip()
    if any(
        bad in title_low
        for bad in ("corrigendum", "erratum", "correction", "retraction", "comment on", "response to ")
    ) or title_low.endswith(("reply.", "reply")):
        return False
    tokens = entry.get("expectedTitleTokens") or []
    if not all(tok.lower() in title_low for tok in tokens):
        return False
    exp_year = entry.get("expectedYear")
    if exp_year and rec.get("year") and rec["year"] != exp_year:
        # Allow +/- 1 year for epub vs print year (e.g., AUA 2023/2024)
        try:
            if abs(int(rec["year"]) - int(exp_year)) > 1:
                return False
        except ValueError:
            pass
    return True


def main() -> int:
    print(f"Resolving and verifying {len(CATALOG)} primary catalog entries...")
    resolved = []
    entry_candidates: dict[str, list[str]] = {}
    crossref_only: dict[str, dict] = {}
    failures: list[str] = []

    # 1. Resolve candidate PMIDs via PubMed esearch
    for idx, entry in enumerate(CATALOG, 1):
        eid = entry["id"]
        try:
            if entry.get("nct"):
                print(f"  [{idx}/{len(CATALOG)}] ClinicalTrials.gov {entry['nct']}...")
                resolved.append(resolve_clinical_trial(entry))
                time.sleep(0.15)
                continue
            if entry.get("fdaType"):
                print(f"  [{idx}/{len(CATALOG)}] openFDA {entry['fdaType']} ({eid})...")
                resolved.append(resolve_fda_entry(entry))
                time.sleep(0.15)
                continue
            if entry.get("manualUrl"):
                print(f"  [{idx}/{len(CATALOG)}] Manual portal {eid}...")
                resolved.append(resolve_manual_entry(entry))
                time.sleep(0.15)
                continue

            hits: list[str] = []
            if entry.get("doi"):
                hits = pubmed_esearch(f'"{entry["doi"]}"[DOI]')
                time.sleep(0.35)
            if not hits and entry.get("pubmedQuery"):
                hits = pubmed_esearch(entry["pubmedQuery"])
                time.sleep(0.35)

            if hits:
                entry_candidates[eid] = hits[:5]
                print(f"  [{idx}/{len(CATALOG)}] {eid} -> candidates {hits[:5]}")
            elif entry.get("doi"):
                ok, cr_title = verify_crossref_doi(entry["doi"], entry.get("expectedTitleTokens"))
                if ok:
                    crossref_only[eid] = {"doi": entry["doi"], "title": cr_title or entry["shortTitle"]}
                    print(f"  [{idx}/{len(CATALOG)}] {eid} -> Crossref DOI only ({entry['doi']})")
                else:
                    failures.append(f"{eid}: Failed both PubMed and Crossref verification (doi={entry.get('doi')}, cr_title={cr_title})")
            else:
                failures.append(f"{eid}: No PubMed hit and no DOI fallback")
        except Exception as e:
            failures.append(f"{eid}: Exception during resolution: {e}")

    # 2. Batch fetch PubMed XML metadata & abstracts for all candidate PMIDs
    unique_pmids = sorted({p for cands in entry_candidates.values() for p in cands})
    print(f"Fetching PubMed XML for {len(unique_pmids)} candidate PMIDs...")
    pubmed_records = {}
    for start in range(0, len(unique_pmids), 50):
        chunk = unique_pmids[start : start + 50]
        pubmed_records.update(pubmed_efetch_batch(chunk))
        time.sleep(0.35)

    # Pick exact matching PMID per entry
    entry_pmids: dict[str, str] = {}
    for entry in CATALOG:
        eid = entry["id"]
        if eid not in entry_candidates:
            continue
        matched_pmid = None
        for cand in entry_candidates[eid]:
            rec = pubmed_records.get(cand)
            if rec and matches_expected(rec, entry):
                matched_pmid = cand
                break
        if matched_pmid:
            entry_pmids[eid] = matched_pmid
        else:
            first_rec = pubmed_records.get(entry_candidates[eid][0], {})
            failures.append(
                f"{eid}: None of candidates {entry_candidates[eid]} matched tokens {entry.get('expectedTitleTokens')} (top got '{first_rec.get('title', '')}')"
            )

    # 3. Enrich each PubMed/Crossref entry with OA links & Crossref DOI verification (concurrent)
    print(f"Enriching {len(entry_pmids) + len(crossref_only)} PubMed/Crossref entries with OA discovery...", flush=True)
    url_check_targets: set[str] = set()
    staged_entries: list[dict] = []

    def enrich_one(entry: dict) -> dict | None:
        eid = entry["id"]
        if entry.get("nct") or entry.get("fdaType") or entry.get("manualUrl"):
            return None
        if eid not in entry_pmids and eid not in crossref_only:
            return None
        if eid in crossref_only:
            doi = crossref_only[eid]["doi"]
            oa_links = fetch_unpaywall_oa(doi)
            return {
                "mode": "crossref",
                "entry": entry,
                "doi": doi,
                "oa_links": oa_links,
                "urls": [l["url"] for l in oa_links],
            }
        pmid = entry_pmids[eid]
        rec = pubmed_records[pmid]
        doi = rec.get("doi") or entry.get("doi")
        pmcid = rec.get("pmcid")
        candidate_free_links = []
        for sl in entry.get("societyUrls", []):
            candidate_free_links.append({"label": sl["label"], "url": sl["url"], "kind": "society"})
        if pmcid:
            pmc_url = f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/"
            candidate_free_links.append({"label": f"PMC Free Full Text ({pmcid})", "url": pmc_url, "kind": "pmc"})
        else:
            for l in fetch_europepmc_oa(pmid, doi):
                if not any(x["url"] == l["url"] for x in candidate_free_links):
                    candidate_free_links.append(l)
        if not any(l["kind"] in ("pmc", "oa") for l in candidate_free_links) and doi:
            for l in fetch_unpaywall_oa(doi):
                if not any(x["url"] == l["url"] for x in candidate_free_links):
                    candidate_free_links.append(l)
        pubmed_url = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
        urls = [l["url"] for l in candidate_free_links] + [pubmed_url]
        return {
            "mode": "pubmed",
            "entry": entry,
            "pmid": pmid,
            "rec": rec,
            "doi": doi,
            "pmcid": pmcid,
            "candidate_free_links": candidate_free_links,
            "pubmed_url": pubmed_url,
            "urls": urls,
        }

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for res in ex.map(enrich_one, CATALOG):
            if res:
                for u in res.pop("urls", []):
                    url_check_targets.add(u)
                staged_entries.append(res)

    # Concurrent live URL verification
    print(f"Checking live HTTP reachability for {len(url_check_targets)} unique URLs (6 workers)...", flush=True)
    url_results: dict[str, tuple[bool, int | str]] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        fut_map = {ex.submit(check_url_live, u): u for u in sorted(url_check_targets)}
        for fut in concurrent.futures.as_completed(fut_map):
            u = fut_map[fut]
            try:
                url_results[u] = fut.result()
            except Exception as e:
                url_results[u] = (False, str(e))

    # Concurrent Crossref DOI verification
    dois_to_check = sorted({s["doi"] for s in staged_entries if s.get("doi")})
    print(f"Verifying {len(dois_to_check)} DOIs via Crossref API...")
    doi_results: dict[str, bool] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        fut_map = {ex.submit(verify_crossref_doi, d): d for d in dois_to_check}
        for fut in concurrent.futures.as_completed(fut_map):
            d = fut_map[fut]
            try:
                ok_cr, _ = fut.result()
                doi_results[d] = ok_cr
            except Exception:
                doi_results[d] = False

    # Finalize resolved entries
    for st in staged_entries:
        entry = st["entry"]
        eid = entry["id"]
        if st["mode"] == "crossref":
            doi = st["doi"]
            verified_links = []
            for l in st["oa_links"]:
                ok, _ = url_results.get(l["url"], (False, "unchecked"))
                if ok:
                    verified_links.append(l)
            doi_url = f"https://doi.org/{doi}"
            verified_links.append({"label": f"Publisher DOI ({doi})", "url": doi_url})
            has_oa = any(l.get("kind") == "oa" for l in verified_links)
            access_status = "free_full_text" if has_oa else "abstract_free_paywalled"
            primary_url = verified_links[0]["url"]
            for i, l in enumerate(verified_links):
                l.pop("kind", None)
                l["isPrimary"] = (i == 0)
            resolved.append({
                "id": eid,
                "shortTitle": entry["shortTitle"],
                "kind": entry["kind"],
                "procedures": entry["procedures"],
                "matchPatterns": entry["matchPatterns"],
                "doi": doi,
                "fullCitation": crossref_only[eid]["title"],
                "accessStatus": access_status,
                "primaryUrl": primary_url,
                "links": verified_links,
                "whereToObtain": (
                    "Open-access full text available at the primary link above."
                    if has_oa
                    else "Recently published / Crossref-indexed article (not yet indexed in PubMed). Full text requires journal subscription or institutional library access via DOI."
                ),
                "abstractText": "",
                "abstractSource": "Crossref Metadata",
                "verifiedDate": dt.date.today().isoformat(),
            })
            continue

        pmid = st["pmid"]
        rec = st["rec"]
        doi = st["doi"]
        pmcid = st["pmcid"]
        pubmed_url = st["pubmed_url"]
        ok_pm, st_pm = url_results.get(pubmed_url, (False, "unchecked"))
        if not ok_pm:
            failures.append(f"{eid}: PubMed page unreachable for {pmid}: {st_pm}")
            continue

        final_links = []
        seen_urls = set()
        for l in st["candidate_free_links"]:
            ok_u, st_u = url_results.get(l["url"], (False, "unchecked"))
            if ok_u and l["url"] not in seen_urls:
                seen_urls.add(l["url"])
                final_links.append({"label": l["label"], "url": l["url"], "_kind": l["kind"]})
            elif not ok_u:
                print(f"  [WARN] Dropped unreachable {l['kind']} URL ({st_u}): {l['url']}")

        final_links.append({"label": f"PubMed Abstract ({pmid})", "url": pubmed_url, "_kind": "pubmed"})
        if doi and doi_results.get(doi):
            final_links.append({"label": f"Publisher DOI ({doi})", "url": f"https://doi.org/{doi}", "_kind": "doi"})

        has_free_full = any(l["_kind"] in ("pmc", "oa", "society") for l in final_links)
        if has_free_full:
            access_status = "free_full_text"
            free_kind = next(l["_kind"] for l in final_links if l["_kind"] in ("pmc", "oa", "society"))
            if free_kind == "pmc":
                where_to_obtain = f"Free full text in PubMed Central ({pmcid or 'PMC'}) plus free PubMed abstract inline."
            elif free_kind == "society":
                where_to_obtain = "Free full clinical guideline available on the official society guideline page, plus free PubMed abstract inline."
            else:
                where_to_obtain = "Open-access full text available via the primary link above, plus free PubMed abstract inline."
        else:
            access_status = "abstract_free_paywalled"
            where_to_obtain = entry.get(
                "paywallHint",
                "Free PubMed abstract available inline and via PubMed. Full text requires journal subscription, institutional library access, or interlibrary loan via DOI.",
            )

        primary_url = final_links[0]["url"]
        for i, l in enumerate(final_links):
            l.pop("_kind", None)
            l["isPrimary"] = (i == 0)

        resolved.append({
            "id": eid,
            "shortTitle": entry["shortTitle"],
            "kind": entry["kind"],
            "procedures": entry["procedures"],
            "matchPatterns": entry["matchPatterns"],
            "pmid": pmid,
            "pmcid": pmcid,
            "doi": doi,
            "fullCitation": rec["fullCitation"],
            "accessStatus": access_status,
            "primaryUrl": primary_url,
            "links": final_links,
            "whereToObtain": where_to_obtain,
            "abstractText": rec["abstractText"],
            "abstractSource": f"NCBI PubMed (PMID {pmid})",
            "verifiedDate": dt.date.today().isoformat(),
        })

    # Write sources/citations.json
    payload = {
        "generatedAt": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "count": len(resolved),
        "citations": resolved,
    }
    OUT_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Summary stats
    by_status = {}
    with_abs = sum(1 for c in resolved if c.get("abstractText"))
    for c in resolved:
        by_status[c["accessStatus"]] = by_status.get(c["accessStatus"], 0) + 1
    print(f"\nWrote {len(resolved)} verified citations to {OUT_PATH}")
    print(f"Access breakdown: {by_status}")
    print(f"Inline abstracts/summaries populated: {with_abs} / {len(resolved)}")

    # Audit policies/*.md for mismatched PMIDs/DOIs
    print("\n--- Auditing policies/*.md identifiers against verified catalog ---")
    mismatches = 0
    for p in sorted(POLICIES_DIR.glob("*.md")):
        txt = p.read_text(encoding="utf-8")
        secs = re.findall(r"^(## .+?)\n([\s\S]*?)(?=\n## |\Z)", txt, re.M)
        for h, b in secs:
            if not re.search(r"RCT|Guideline|Citation|Evidence|Literature|Reference", h, re.I):
                continue
            for c in resolved:
                if "*" not in c["procedures"] and not any(p.stem.startswith(pr + "_") for pr in c["procedures"]):
                    continue
                if any(re.search(pat, b, re.I) for pat in c["matchPatterns"]):
                    # Check if a DOI or PMID on the matching line/item disagrees
                    for item in re.split(r"\n(?=\d+\.\s+)", "\n" + b.strip()):
                        if any(re.search(pat, item, re.I) for pat in c["matchPatterns"]):
                            # Look for PMIDs on the specific line mentioning this study
                            for ln in item.splitlines():
                                if any(re.search(pat, ln, re.I) for pat in c["matchPatterns"]):
                                    found_pmids = re.findall(r"PMID[:\s`]+(\d{6,9})", ln)
                                    if c.get("pmid") and found_pmids and c["pmid"] not in found_pmids:
                                        # Only flag if this line isn't a multi-citation line containing other matched PMIDs
                                        other_pmids = {x.get("pmid") for x in resolved if x.get("pmid")}
                                        for fp in found_pmids:
                                            if fp not in other_pmids:
                                                print(f"  [MISMATCH] {p.name}: found PMID {fp}, verified PMID for {c['id']} is {c['pmid']}")
                                                mismatches += 1
    print(f"Audit complete. Unknown/mismatched PMIDs flagged: {mismatches}")
    if failures:
        print(f"\n=== FAILURES ({len(failures)}) ===")
        for f in failures:
            print(f"  [FAIL] {f}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
