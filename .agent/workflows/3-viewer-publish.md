---
description: Rebuild the IR Policy Viewer data, regenerate the standalone HTML, and push to GitHub Pages
---

# 3. Policy Viewer Build & Publish Workflow

Run this workflow whenever any policy file in `policies/` or UI file in `viewer/` is added or updated:

1. **Validate all policy files** against schema, coding, and anti-regression rules (must exit 0 before building):
   ```bash
   python3 viewer/validate_policies.py
   ```
2. **Rebuild `viewer/data.js`** from all `policies/*.md` files (update `PROCEDURE_LABELS` in `viewer/build_data.py` first if a new procedure was added):
   ```bash
   python3 viewer/build_data.py
   ```
3. **Regenerate the standalone single-file HTML** (`viewer/ir_policy_viewer.html`):
   ```bash
   python3 -c 'from pathlib import Path; html = Path("viewer/index.html").read_text(); data = Path("viewer/data.js").read_text().replace("</script>", "<" + "/script>"); Path("viewer/ir_policy_viewer.html").write_text(html.replace("<script src=\"data.js\"></script>", "<script>\n" + data + "\n</script>"))'
   ```
4. **Commit and push to `main`** (triggers `.github/workflows/pages.yml` to update `https://drspaceman6mt.github.io/IRPolicyViewer/`):
   ```bash
   git add .
   git commit -m "Update IR policy viewer"
   git push origin main
   ```
