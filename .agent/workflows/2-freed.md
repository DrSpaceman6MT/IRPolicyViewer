---
description: Build one ultra-lean, copy-paste-ready telemedicine Freed.ai Structured Template per procedure using Freed's exact SECTION / SUBSECTION / FIXED TEXT SUBSECTION hierarchy
---

# 2. Freed.ai Structured Template Generation Workflow (Ultra-Lean Telemedicine + Unified Bottom PA Section)

1. **Read All Procedure Policy Files**: When given a disease process or procedure name (e.g., `PAE`, `UFE`, `GAE`, `PeVD`, `HAE`, `vertebral_augmentation`, `y90`, `renal_cryoablation`), read ALL saved payer policy files for that procedure inside `policies/`. Never include any patient PHI.
2. **Build One Ultra-Lean Unified Template per Procedure**: Synthesize the **most restrictive criteria** across all analyzed payers into **one** concise, copy-paste-ready plain-text Freed.ai template saved to `templates/<procedure>_freed.md`.
3. **Use Freed's Exact `SECTION` / `SUBSECTION` Hierarchy (Zero Double-Documentation)**:
   - Top half (Clean Telemedicine Narrative — **0 `MISSING` flags**):
     - `SECTION: HPI` → `SUBSECTION: Clinical Narrative` (1 field, 2–3 sentences).
     - `SECTION: Relevant History` → `SUBSECTION: History & Risk` (2 omit-if-not-mentioned fields).
     - `SECTION: Objective` → `SUBSECTION: Telemedicine & Reviewed Findings` (2 telemedicine-only fields using `(If not mentioned, omit this line)` — **never** include fabricated hands-on physical exam normal defaults).
     - `SECTION: Assessment & Plan` → `SUBSECTION: Clinical Assessment & Plan` (3 concise fields).
   - Bottom half (**ONE single `SECTION: Prior Authorization Summary`** containing concise internal subsections):
     - `SUBSECTION: Clinical & Conservative Criteria` (2–3 ultra-concise hard-stop lines using `(If not mentioned during encounter, output: "MISSING - VERIFY FOR PRIOR AUTH")`).
     - `SUBSECTION: Imaging, Clearance & Exclusions` (3–4 ultra-concise hard-stop lines using `(If not mentioned during encounter, output: "MISSING - VERIFY FOR PRIOR AUTH")`).
     - `SUBSECTION: Conditional Criteria` (2 concise situational lines using `(If not mentioned, omit this line)`).
     - `FIXED TEXT SUBSECTION: Medical Necessity & Evidence Summary` (compact 3–4 line payer-agnostic Pre-Appeal verbatim block, 0 brackets — cites CMS NCD/LCD, society guidelines, and 2–4 landmark RCTs without naming commercial payers or using defensive denial wording).
4. **Enforce Freed.ai Syntax & Copy-Paste Rules**:
   - Every `SUBSECTION` MUST have **≤ 4 `[bracketed instructions]`** with telegraphic length cues (`One line:`, `Exact values:`).
   - Every `[bracketed instruction]` MUST have an anchored literal label outside the bracket (`Label: [...]`).
   - Use pure plain text with zero markdown (`#`, backticks, `*` italics, or outer quotes) so every section and subsection pastes cleanly into Freed.ai's Structured Template Builder.
