#!/usr/bin/env python3
"""Schema, coding, and anti-regression validator for policies/*.md."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POLICIES_DIR = ROOT / "policies"

EXPECTED_PROCS = [
    "aliya_pef", "barrigel", "brto", "cholecystostomy_spyglass", "dips",
    "endoavf", "frozen_shoulder_embolization", "gae", "hae", "pae", "pevd",
    "renal_cryoablation", "tips", "ufe", "venous_insufficiency",
    "vertebral_augmentation", "y90",
]

EXPECTED_PAYERS = [
    "aetna", "cigna", "fidelis_wellcare", "highmark_bcbs_wny",
    "independent_health", "magnacare_ny_ipa", "mvp", "ngs_medicare",
    "uhc", "univera",
]

CPT_RE = re.compile(r"\b(\+?\d{5}|\d{4}[A-Z])\b")
HCPCS_RE = re.compile(r"\b([A-Z]\d{4})\b")
ICD10_RE = re.compile(r"\b([A-TV-Z][0-9][0-9AB](?:\.[0-9A-TV-Z]{1,4})?)\b")


def parse_stem(stem: str):
    for proc in sorted(EXPECTED_PROCS, key=len, reverse=True):
        prefix = proc + "_"
        if stem.startswith(prefix):
            return proc, stem[len(prefix):]
    return None, None


def extract_meta_normalized(text: str) -> dict:
    """Parse top-level header metadata (including multi-line bullet lists) before first '---' or '## '."""
    raw_blocks = {}
    current_key = None
    for line in text.splitlines():
        stripped = line.strip()
        if stripped == "---" or stripped.startswith("## "):
            break
        if not stripped or stripped.startswith("# "):
            continue
        m = re.match(r"^- \*\*(.+?)\*\*:\s*(.*)$", stripped)
        if m and not line.startswith("  "):
            current_key = m.group(1).strip()
            val = m.group(2).strip()
            raw_blocks[current_key] = [val] if val else []
        elif current_key and line.startswith("  "):
            sub = re.sub(r"^\s*[-*]\s+", "", line).strip()
            if sub:
                raw_blocks[current_key].append(sub)

    joined = {k: "; ".join(v) for k, v in raw_blocks.items() if v}

    # Normalize key variants to canonical viewer/validator keys
    norm = dict(joined)
    for k, v in joined.items():
        kl = k.lower()
        if kl.startswith("primary cpt code"):
            norm["Primary CPT Code"] = v
        elif kl.startswith("common icd-10-cm code"):
            norm["Common ICD-10-CM Codes"] = v
        elif kl == "official policy reference":
            norm["Official Policy Reference"] = v
    return norm


def main():
    files = sorted(POLICIES_DIR.glob("*.md"))
    errors = []
    warnings = []

    found_pairs = set()
    for f in files:
        proc, payer = parse_stem(f.stem)
        if not proc or payer not in EXPECTED_PAYERS:
            errors.append(f"{f.name}: Invalid filename slug (expected <procedure>_<payer>.md)")
            continue
        found_pairs.add((proc, payer))

        text = f.read_text(encoding="utf-8")
        meta = extract_meta_normalized(text)

        # Required canonical metadata fields
        for req_key in ["Procedure", "Payer", "Primary CPT Code", "Common ICD-10-CM Codes", "Official Policy Reference"]:
            if not meta.get(req_key):
                errors.append(f"{f.name}: Missing or empty required header field '{req_key}'")

        # Validate code formats inside CPT and ICD-10 fields
        cpt_val = meta.get("Primary CPT Code", "")
        if cpt_val and not (CPT_RE.search(cpt_val) or HCPCS_RE.search(cpt_val)):
            errors.append(f"{f.name}: No valid CPT/HCPCS code pattern found in Primary CPT Code: {cpt_val[:80]}")

        icd_val = meta.get("Common ICD-10-CM Codes", "")
        if icd_val and not ICD10_RE.search(icd_val):
            errors.append(f"{f.name}: No valid ICD-10-CM code pattern found in Common ICD-10-CM Codes: {icd_val[:80]}")

        # Required ## (a) Coverage Status section
        m_cov = re.search(r"## \(a\) Coverage Status\s+(.+?)(?=\n---|\n## )", text, re.S)
        if not m_cov:
            errors.append(f"{f.name}: Missing or malformed '## (a) Coverage Status' section")

        # Minimum checkbox count
        cbs = [ln for ln in text.splitlines() if re.match(r"^\s*-\s+\[([ xX])\]\s+", ln)]
        if len(cbs) < 10:
            errors.append(f"{f.name}: Expected >= 10 checklist items ('- [ ]'), found {len(cbs)}")

        # Anti-regression checks from audit
        if payer == "highmark_bcbs_wny" and "HHO-DE" in text:
            errors.append(f"{f.name}: Out-of-state Delaware Medicaid policy 'HHO-DE' cited in WNY file")

        if payer == "univera" and "Medical 256" in text:
            errors.append(f"{f.name}: Cigna/Sentara policy 'Medical 256' misattributed to Univera/Excellus")

        if f.name == "barrigel_ngs_medicare.md" and re.search(r"Billing and Coding Article\s*`?A58100", text, re.I):
            errors.append(f"{f.name}: Article A58100 mislabeled as Billing and Coding Article (it is Response to Comments)")

        if f.name in ("venous_insufficiency_aetna.md", "venous_insufficiency_uhc.md"):
            if not re.search(r"(MOCA|36473).{0,180}(experimental|investigational|unproven|not medically necessary)", text, re.I | re.S):
                errors.append(f"{f.name}: MOCA (36473) must be explicitly flagged as experimental/unproven/non-covered")

        if payer == "ngs_medicare" and "wellpoint federal" not in text.lower():
            errors.append(f"{f.name}: Missing Wellpoint Federal MAC transition reference")

        if f.name == "tips_cigna.md" and "0256" not in text:
            errors.append(f"{f.name}: Missing Cigna Policy 0256 reference")

        if f.name == "pae_highmark_bcbs_wny.md":
            if "S-275-014" not in text:
                errors.append(f"{f.name}: Missing Highmark Policy S-275-014 reference")
            if m_cov and re.search(r"^\s*-\s+\*\*Status\*\*:\s*\*\*(Investigational|Experimental|Non-Covered)", m_cov.group(1), re.I | re.M):
                errors.append(f"{f.name}: PAE is covered under S-275-014 and must not be classified as Investigational/Non-Covered")

        if f.name == "pevd_highmark_bcbs_wny.md":
            if "S-172-002" not in text:
                errors.append(f"{f.name}: Missing Highmark Policy S-172-002 reference")
            if m_cov and not re.search(r"experimental\s*/?\s*investigational|non-covered", m_cov.group(1).splitlines()[0], re.I):
                errors.append(f"{f.name}: PCS embolization must be classified as Experimental/Investigational (Non-Covered) under S-172-002")

        if f.name == "renal_cryoablation_highmark_bcbs_wny.md":
            if "S-137-006" not in text:
                errors.append(f"{f.name}: Missing Highmark Policy S-137-006 reference")
            if "S-158" in text:
                errors.append(f"{f.name}: Outdated/incorrect Highmark policy number S-158 still present (should be S-137-006)")

        if f.name == "pevd_independent_health.md" and "M20180518036" not in text:
            errors.append(f"{f.name}: Missing Independent Health Policy M20180518036 reference")

        if f.name == "venous_insufficiency_independent_health.md":
            if "M050801572" not in text:
                errors.append(f"{f.name}: Missing Independent Health Policy M050801572 reference")
            if not re.search(r"(MOCA|ClariVein|36473).{0,180}(experimental|investigational)", text, re.I | re.S):
                errors.append(f"{f.name}: MOCA (36473) must be flagged as experimental/investigational under M050801572")

        if f.name == "pevd_fidelis_wellcare.md" and "A-0567" not in text:
            errors.append(f"{f.name}: Missing MCG A-0567 reference")

        if f.name == "venous_insufficiency_fidelis_wellcare.md":
            if not (re.search(r"lidocaine allergy", text, re.I) and re.search(r"small saphenous vein", text, re.I)):
                errors.append(f"{f.name}: Must document CP.MP.146 VenaSeal restriction (SSV only, or GSV with lidocaine allergy)")

        if f.name == "venous_insufficiency_univera.md":
            if not re.search(r"(MOCA|36473).{0,180}investigational", text, re.I | re.S):
                errors.append(f"{f.name}: MOCA (36473) must be flagged as investigational under Policy 7.01.47")

        # Non-fatal provenance warnings
        if not re.search(r"(effective|last reviewed|revision date)", text, re.I):
            warnings.append(f"{f.name}: No explicit effective/revision date string recorded")

    # Matrix completeness check
    missing_pairs = [
        f"{pr}_{py}.md" for pr in EXPECTED_PROCS for py in EXPECTED_PAYERS
        if (pr, py) not in found_pairs
    ]
    for mp in missing_pairs:
        errors.append(f"Missing required matrix file: policies/{mp}")

    print(f"Validated {len(files)} policy files ({len(EXPECTED_PROCS)} procedures x {len(EXPECTED_PAYERS)} payers).")
    print(f"Errors: {len(errors)} | Warnings: {len(warnings)}")
    if errors:
        print("\n=== VALIDATION ERRORS ===")
        for e in errors:
            print(f"  [ERROR] {e}")
        sys.exit(1)

    print("PASS: All 170 policy files satisfy schema, coding, and anti-regression guardrails.")


if __name__ == "__main__":
    main()
