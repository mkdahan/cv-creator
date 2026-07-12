---
name: cv-creator
description: >-
  Build professional, ATS-optimized CVs/resumes (multi-role, multi-language, Designed + ATS-plain,
  PDF + Word) from source materials without inventing facts. Use when creating, redesigning,
  translating, or exporting CVs or resumes.
disable-model-invocation: true
---

# Skill: CV Creator

Build role-targeted CVs that pass ATS and look sharp to humans.

## When to use
- User asks for a CV / resume redesign, variants by role, EN/HE (or other) versions, PDF/Word export.
- User wants an ATS-safe layout or a "studio" to maintain CV content.

## Inputs to collect (if missing)
1. Source materials (PDF/DOC/notes)
2. Target role(s) and languages
3. Confirmed differentiators (optional Agentic AI / LLM block, publications, portfolio)
4. Page budget (default: fit **one A4** unless user says otherwise)
5. Styles: Designed, ATS-plain, or both

## Steps
1. **Truth extract** — pull only stated facts. Mark unknowns; ask before adding.
2. **Per-role outline** — Summary → (optional differentiator) → Skills → Experience → Education → extras.
3. **Bullet craft** — `action verb + technology + outcome + scale`. Strongest bullet first. No fluff.
4. **Keyword placement** — put critical terms in Skills *and* one Experience bullet (ATS + human).
5. **Layout** — single column; standard section headers; Calibri/Segoe/Arial; body ~9.3–10.5pt.
6. **Implement studio** (recommended):
   - `cv_data.js` — all wording (single source of truth)
   - `cv_render.js` — `buildCV(role, lang, style)`
   - `cv_style.css` — Designed + `.ats` overrides + `@media print` A4
   - `CV_Studio.html` — role/lang/style toggles, print PDF, Word download
   - `Generate_PDFs.ps1` / `.bat` — Edge/Chrome headless `--print-to-pdf`
7. **Fit check** — if content spills past one page: shrink highlight padding/line-height first,
   then tighten section margins, then shorten wording — keep impact keywords.
8. **Snapshot** — before a "make it more perfect" pass, copy current files to `_vN_backup/`.
9. **Export** — regenerate all requested PDF/Word variants; confirm filenames are clear
   (`CV_<Name>_<role>_<lang>[_ATS].pdf`).

## Design rules (ATS + recruiter)
See [reference.md](reference.md) for the full checklist. Essentials:
- Single column; no icons/photos/skill-bars/layout-tables
- Headers: Professional Summary, Technical Skills, Professional Experience, Education, Publications
- Dates right-aligned; use "Present" not "Current"
- Designed style: restrained accent color; ATS-plain: pure black on white, no backgrounds

## Accuracy rules
- Never claim leadership/training/ownership the user did not confirm.
- Prefer "built automation" over "led training" when unsure.
- On correction, fix all role × language copies in the data file at once.

## Optional Agentic AI highlight
If the user wants an LLM/Agentic AI differentiator, use a short dedicated section + Skills keywords.
Keep it **dense** (padding/line-height tight) so it does not blow the page budget.
Suggested EN shape (adapt, do not invent tools they lack):

> Built a **multi-agent** development workflow in VS Code with GitHub Copilot — structured prompt
> engineering across **Agents, Skills, and Instructions**, using **Copilot Edits** for
> self-correcting execution, autonomous context debugging and **meta-prompting** to compress
> development cycles.

## Done when
- [ ] Facts match source / user confirmations
- [ ] Each role × language variant is coherent
- [ ] Fits agreed page length
- [ ] PDF + Word exports work; ATS variant if requested
- [ ] Prior version snapshotted if this was a revision
