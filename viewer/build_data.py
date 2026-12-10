#!/usr/bin/env python3
"""Build viewer/data.js from all policies/*.md files."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POLICIES_DIR = ROOT / "policies"
MANIFEST_PATH = ROOT / "sources" / "manifest.json"
CITATIONS_PATH = ROOT / "sources" / "citations.json"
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
    """Parse multi-line header metadata before first '---' or '## ' and normalize canonical keys."""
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


def extract_coverage_info(text: str):
    """Extract coverage status summary and whether the primary procedure is investigational/non-covered."""
    m = re.search(r"## \(a\) Coverage Status\s+(.+?)(?=\n---|\n## )", text, re.S)
    if not m:
        return False, ""
    block = m.group(1).strip()
    first_lines = [ln.strip() for ln in block.splitlines() if ln.strip().startswith("- ")][:2]
    summary = " ".join(first_lines)
    first_bullet = first_lines[0].lower() if first_lines else ""
    primary_part = first_bullet.split(";")[0]
    is_covered_primary = any(
        ok in primary_part
        for ok in [
            "covered (medically necessary)",
            "covered with medical necessity",
            "covered with strict medical necessity",
            "proven and medically necessary",
            "proven / medically necessary",
            "medically necessary / covered",
            "broadly covered",
        ]
    )
    # Check full first_bullet (not truncated at ';') unless primary_part already established covered status
    check_text = primary_part if is_covered_primary else first_bullet
    is_inv = (not is_covered_primary) and any(
        kw in check_text
        for kw in [
            "experimental",
            "investigational",
            "unproven",
            "not medically necessary",
            "non-covered",
        ]
    )
    return is_inv, summary


def load_manifest_index():
    if not MANIFEST_PATH.exists():
        return []
    try:
        return json.loads(MANIFEST_PATH.read_text(encoding="utf-8")).get("sources", [])
    except Exception:
        return []


def load_citations():
    if not CITATIONS_PATH.exists():
        return []
    try:
        return json.loads(CITATIONS_PATH.read_text(encoding="utf-8")).get("citations", [])
    except Exception:
        return []


def match_policy_citations(proc: str, markdown: str, citations: list) -> list[str]:
    """Match all verified citations referenced in the policy's citation section(s)."""
    secs = re.findall(r"^(## .+?)\n([\s\S]*?)(?=\n## |\Z)", markdown, re.M)
    cit_text = "\n".join(
        f"{h}\n{b}"
        for h, b in secs
        if re.search(r"RCT|Guideline|Citation|Evidence|Literature|Reference", h, re.I)
    )
    if not cit_text:
        return []

    eligible = [
        c for c in citations
        if "*" in c.get("procedures", []) or proc in c.get("procedures", [])
    ]

    # Collect matches ordered by earliest occurrence in the citation section
    matched_positions = []
    for c in eligible:
        earliest = None
        for pat in c.get("matchPatterns", []):
            m = re.search(pat, cit_text, re.I)
            if m:
                if earliest is None or m.start() < earliest:
                    earliest = m.start()
        if earliest is not None:
            matched_positions.append((earliest, c["id"]))

    matched_positions.sort(key=lambda x: x[0])
    return [cid for _, cid in matched_positions]


def resolve_source_info(proc: str, payer: str, meta: dict, manifest_sources: list):
    matches = [
        s for s in manifest_sources
        if s.get("payer") == payer and proc in s.get("procedures", [])
    ]
    ref_lower = meta.get("Official Policy Reference", "").lower()
    no_standalone = any(
        ph in ref_lower
        for ph in ["no standalone", "no dedicated", "no restrictive", "no specific", "no cms national"]
    )
    if payer in ("independent_health", "mvp"):
        tier = "TIER_2_PORTAL_OR_DELEGATED_UM"
    elif payer == "magnacare_ny_ipa":
        tier = "TIER_3_NO_STANDALONE_POLICY"
    elif no_standalone:
        tier = "TIER_3_NO_STANDALONE_POLICY"
    elif matches:
        tier = matches[0].get("source_tier", "TIER_1_PUBLIC_POLICY")
    else:
        tier = "TIER_1_PUBLIC_POLICY"

    refs = [
        {
            "policy_id": s.get("policy_id"),
            "url": s.get("url"),
            "access": s.get("access"),
            "review_cadence": s.get("review_cadence"),
            "last_checked": s.get("last_checked"),
            "effective_date": s.get("effective_date"),
        }
        for s in matches
    ]
    return tier, refs


def main():
    manifest_sources = load_manifest_index()
    citations = load_citations()
    citations_by_id = {c["id"]: c for c in citations}
    records = []
    for path in sorted(POLICIES_DIR.glob("*.md")):
        proc, payer = parse_filename(path.stem)
        if not proc or not payer:
            continue
        content = path.read_text(encoding="utf-8")
        meta = extract_meta(content)
        is_inv, cov_summary = extract_coverage_info(content)
        source_tier, source_refs = resolve_source_info(proc, payer, meta, manifest_sources)
        citation_ids = match_policy_citations(proc, content, citations)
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
            "sourceTier": source_tier,
            "sourceRefs": source_refs,
            "citationIds": citation_ids,
            "markdown": content,
        })

    payload = {
        "procedures": [
            {"id": k, "label": v} for k, v in PROCEDURE_LABELS.items()
        ],
        "payers": [
            {"id": k, "label": v} for k, v in PAYER_LABELS.items()
        ],
        "citationsById": citations_by_id,
        "policies": records,
    }

    OUT_FILE.write_text(
        "window.IR_POLICIES_DATA = " + json.dumps(payload, indent=2) + ";\n",
        encoding="utf-8",
    )
    print(f"Wrote {len(records)} policies to {OUT_FILE}")


if __name__ == "__main__":
    main()
