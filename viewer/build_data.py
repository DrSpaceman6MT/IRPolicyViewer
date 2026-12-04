#!/usr/bin/env python3
"""Build viewer/data.js from all policies/*.md files."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POLICIES_DIR = ROOT / "policies"
OUT_FILE = Path(__file__).resolve().parent / "data.js"

PROCEDURE_LABELS = {
    "aliya_pef": "Aliya PEF (Pulsed Electric Field Ablation)",
    "barrigel": "Barrigel Rectal Spacer",
    "brto": "BRTO / PARTO / CARTO (Gastric Varices)",
    "cholecystostomy_spyglass": "Cholecystostomy Tube for SpyGlass",
    "dips": "DIPS (Direct Intrahepatic Portosystemic Shunt)",
    "endoavf": "EndoAVF Creation (Ellipsys / WavelinQ)",
    "frozen_shoulder_embolization": "Frozen Shoulder Embolization (TAE)",
    "gae": "GAE (Genicular Artery Embolization)",
    "hae": "HAE (Hemorrhoidal Artery Embolization)",
    "pae": "PAE (Prostatic Artery Embolization)",
    "pevd": "PeVD / PCS (Pelvic Venous Disease)",
    "renal_cryoablation": "Renal Cryoablation",
    "tips": "TIPS (Transjugular Intrahepatic Portosystemic Shunt)",
    "ufe": "UFE (Uterine Fibroid Embolization)",
    "venous_insufficiency": "Venous Insufficiency (CVI / Varicose Veins)",
    "vertebral_augmentation": "Vertebral Augmentation (Kyphoplasty / Vertebroplasty)",
    "y90": "Y90 Radioembolization",
}

PAYER_LABELS = {
    "aetna": "Aetna",
    "cigna": "Cigna",
    "fidelis_wellcare": "Fidelis Care / Wellcare",
    "highmark_bcbs_wny": "Highmark BCBS WNY",
    "independent_health": "Independent Health",
    "magnacare_ny_ipa": "MagnaCare NY IPA",
    "mvp": "MVP Health Care",
    "ngs_medicare": "NGS Medicare",
    "uhc": "UnitedHealthcare (UHC)",
    "univera": "Univera Healthcare",
}


def parse_filename(stem: str):
    for proc in sorted(PROCEDURE_LABELS.keys(), key=len, reverse=True):
        prefix = proc + "_"
        if stem.startswith(prefix):
            payer = stem[len(prefix):]
            return proc, payer
    return None, None


def extract_meta(text: str):
    meta = {}
    for line in text.splitlines()[:20]:
        m = re.match(r"^- \*\*(.+?)\*\*:\s*(.+)$", line.strip())
        if m:
            meta[m.group(1)] = m.group(2)
    return meta


def extract_coverage_info(text: str):
    """Extract coverage status summary and whether the primary procedure is investigational/non-covered."""
    m = re.search(r"## \(a\) Coverage Status\s+(.+?)(?=\n---|\n## )", text, re.S)
    if not m:
        return False, ""
    block = m.group(1).strip()
    first_lines = [ln.strip() for ln in block.splitlines() if ln.strip().startswith("- ")][:2]
    summary = " ".join(first_lines)
    # Flag as investigational/unproven only if primary status is NOT "covered" / "proven and medically necessary"
    first_bullet = first_lines[0].lower() if first_lines else ""
    primary_part = first_bullet.split(";")[0]
    is_covered_primary = any(
        ok in primary_part
        for ok in [
            "covered (medically necessary)",
            "covered with medical necessity",
            "proven and medically necessary",
        ]
    )
    is_inv = (not is_covered_primary) and any(
        kw in primary_part
        for kw in [
            "experimental",
            "investigational",
            "unproven",
            "not medically necessary",
            "non-covered",
        ]
    )
    return is_inv, summary


def main():
    records = []
    for path in sorted(POLICIES_DIR.glob("*.md")):
        proc, payer = parse_filename(path.stem)
        if not proc or not payer:
            continue
        content = path.read_text(encoding="utf-8")
        meta = extract_meta(content)
        is_inv, cov_summary = extract_coverage_info(content)
        records.append({
            "id": path.stem,
            "procedure": proc,
            "procedureLabel": PROCEDURE_LABELS.get(proc, proc),
            "payer": payer,
            "payerLabel": PAYER_LABELS.get(payer, payer),
            "filename": f"policies/{path.name}",
            "meta": meta,
            "isInvestigational": is_inv,
            "coverageSummary": cov_summary,
            "markdown": content,
        })

    payload = {
        "procedures": [
            {"id": k, "label": v} for k, v in PROCEDURE_LABELS.items()
        ],
        "payers": [
            {"id": k, "label": v} for k, v in PAYER_LABELS.items()
        ],
        "policies": records,
    }

    OUT_FILE.write_text(
        "window.IR_POLICIES_DATA = " + json.dumps(payload, indent=2) + ";\n",
        encoding="utf-8",
    )
    print(f"Wrote {len(records)} policies to {OUT_FILE}")


if __name__ == "__main__":
    main()
