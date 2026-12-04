#!/usr/bin/env python3
"""Fetch public payer policy snapshots, detect SHA-256 changes, index portal uploads, and print update calendars."""

import argparse
import hashlib
import json
import os
import re
import ssl
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "sources" / "manifest.json"
RAW_DIR = ROOT / "sources" / "raw"
PORTAL_DIR = ROOT / "sources" / "portal_uploads"
CHANGELOG_PATH = ROOT / "sources" / "CHANGE_LOG.md"

USER_AGENT = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def extract_effective_date(text: str):
    patterns = [
        r"(?:Last Review(?:ed)?|Effective Date|Next Review|Revised(?: Date)?)[:\s]+([A-Za-z]+\s+\d{1,2},\s+20\d{2}|\d{1,2}/\d{1,2}/20\d{2})",
    ]
    for pat in patterns:
        m = re.search(pat, text, re.I)
        if m:
            return m.group(1).strip()
    return None


def append_changelog(entries: list[str]):
    if not entries:
        return
    existing = CHANGELOG_PATH.read_text(encoding="utf-8") if CHANGELOG_PATH.exists() else "# Payer Policy Change Log\n\n"
    now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    block = f"\n## {now_str}\n" + "\n".join(entries) + "\n"
    CHANGELOG_PATH.write_text(existing.rstrip() + "\n" + block, encoding="utf-8")


def scan_portal_uploads(manifest: dict) -> list[str]:
    PORTAL_DIR.mkdir(parents=True, exist_ok=True)
    uploads = sorted(
        p for p in PORTAL_DIR.iterdir()
        if p.is_file() and not p.name.startswith(".")
    )
    recorded = manifest.setdefault("portal_uploads", {})
    changes = []
    for p in uploads:
        digest = sha256_bytes(p.read_bytes())
        prev = recorded.get(p.name)
        if not prev or prev.get("sha256") != digest:
            status = "NEW PORTAL PDF" if not prev else "UPDATED PORTAL PDF"
            changes.append(f"- **{status}**: `sources/portal_uploads/{p.name}` (sha256 `{digest[:12]}…`)")
            recorded[p.name] = {
                "sha256": digest,
                "size_bytes": p.stat().st_size,
                "last_indexed": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            }
    return changes


def build_ssl_context():
    for ca_path in ("/etc/ssl/cert.pem", "/etc/ssl/certs/ca-certificates.crt"):
        if Path(ca_path).exists():
            return ssl.create_default_context(cafile=ca_path)
    return ssl.create_default_context()


def cmd_fetch(ci_mode: bool = False):
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    ssl_ctx = build_ssl_context()
    changes = []
    fetched_ok = 0
    fetched_err = 0

    for src in manifest.get("sources", []):
        if src.get("access") != "public_direct":
            continue
        url = src.get("url")
        if not url:
            continue

        payer_dir = RAW_DIR / src["payer"]
        payer_dir.mkdir(parents=True, exist_ok=True)
        ext = ".pdf" if url.lower().endswith(".pdf") else ".html"
        out_path = payer_dir / f"{src['id']}{ext}"

        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(req, timeout=20, context=ssl_ctx) as resp:
                raw_bytes = resp.read()
                last_mod = resp.headers.get("Last-Modified")
                digest = sha256_bytes(raw_bytes)
                prev_digest = src.get("sha256")
                out_path.write_bytes(raw_bytes)

                src["local_file"] = str(out_path.relative_to(ROOT))
                src["last_checked"] = now_iso
                src["http_status"] = resp.status
                if last_mod:
                    src["last_modified_header"] = last_mod
                if ext == ".html":
                    eff = extract_effective_date(raw_bytes.decode("utf-8", errors="ignore"))
                    if eff:
                        src["effective_date"] = eff

                if prev_digest and prev_digest != digest:
                    affected = ", ".join(f"`policies/{pr}_{src['payer']}.md`" for pr in src.get("procedures", []))
                    changes.append(
                        f"- **POLICY CHANGED**: `{src['policy_id']}` ({src['payer']}) — {src['url']} | "
                        f"sha256 `{prev_digest[:10]}` -> `{digest[:10]}` | Review: {affected}"
                    )
                elif not prev_digest:
                    changes.append(
                        f"- **BASELINE ARCHIVED**: `{src['policy_id']}` ({src['payer']}) -> `{src['local_file']}` "
                        f"(sha256 `{digest[:10]}`)"
                    )
                src["sha256"] = digest
                fetched_ok += 1
                print(f"[OK {resp.status}] {src['id']} -> {src['local_file']} ({len(raw_bytes)} bytes)")
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, Exception) as exc:
            src["last_checked"] = now_iso
            src["http_status"] = f"ERROR: {exc}"
            fetched_err += 1
            print(f"[WARN] {src['id']} ({url}): {exc}")

    portal_changes = scan_portal_uploads(manifest)
    changes.extend(portal_changes)

    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    append_changelog(changes)

    print(f"\nFetch summary: {fetched_ok} archived, {fetched_err} errors/blocked, {len(changes)} change log entries.")

    if ci_mode:
        summary_file = os.environ.get("GITHUB_STEP_SUMMARY")
        policy_diffs = [c for c in changes if "POLICY CHANGED" in c]
        if summary_file:
            with open(summary_file, "a", encoding="utf-8") as sf:
                sf.write(f"## Policy Monitor Run ({now_iso})\n")
                sf.write(f"- Public policies fetched: **{fetched_ok}** (errors/blocked: **{fetched_err}**)\n")
                sf.write(f"- Policy content changes detected: **{len(policy_diffs)}**\n\n")
                if policy_diffs:
                    sf.write("### Changed Policies\n" + "\n".join(policy_diffs) + "\n")
        gh_out = os.environ.get("GITHUB_OUTPUT")
        if gh_out:
            with open(gh_out, "a", encoding="utf-8") as go:
                go.write(f"has_changes={'true' if policy_diffs else 'false'}\n")
                go.write(f"change_count={len(policy_diffs)}\n")


def cmd_calendar():
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    print("=== SCHEDULED POLICY UPDATE CALENDAR ===")
    for item in manifest.get("update_calendar", []):
        print(f"\n- {item['window']}")
        print(f"  Scope: {item['scope']}")
        print(f"  Action: {item['recommended_action']}")


def cmd_status():
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    portal_changes = scan_portal_uploads(manifest)
    if portal_changes:
        MANIFEST_PATH.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        append_changelog(portal_changes)

    sources = manifest.get("sources", [])
    print(f"=== SOURCE ARCHIVE STATUS ({len(sources)} manifest entries) ===")
    for s in sources:
        archived = "ARCHIVED" if s.get("local_file") and (ROOT / s["local_file"]).exists() else "NOT_CACHED"
        print(
            f"  [{s['source_tier']:28s}] [{s['access']:15s}] [{archived:10s}] "
            f"{s['id']:26s} | last_checked={s.get('last_checked') or 'never'} | {s['policy_id']}"
        )
    uploads = manifest.get("portal_uploads", {})
    print(f"\nPortal uploads indexed in sources/portal_uploads/: {len(uploads)}")
    for fn, info in uploads.items():
        print(f"  - {fn} (sha256 {info['sha256'][:12]}..., {info['size_bytes']} bytes)")


def main():
    parser = argparse.ArgumentParser(description="Manage primary-source policy archive and update detection.")
    parser.add_argument("--fetch", action="store_true", help="Fetch public_direct URLs and check SHA-256 changes")
    parser.add_argument("--ci", action="store_true", help="Emit GitHub Actions outputs/summary")
    parser.add_argument("--calendar", action="store_true", help="Show scheduled payer update windows")
    parser.add_argument("--status", action="store_true", help="Show offline archive status")
    args = parser.parse_args()

    if args.fetch:
        cmd_fetch(ci_mode=args.ci)
    elif args.calendar:
        cmd_calendar()
    else:
        cmd_status()


if __name__ == "__main__":
    main()
