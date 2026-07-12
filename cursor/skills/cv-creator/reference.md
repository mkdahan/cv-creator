# ATS + design reference for CV Creator

Use this checklist when building or reviewing CVs.

## Structure (recommended order)
1. Name + target title/role line
2. Contact (email, phone, location, optional Scholar/LinkedIn/portfolio) — plain text in body
3. Professional Summary (3–5 lines, role-specific)
4. Optional differentiator (e.g. Agentic AI) — keep compact
5. Technical Skills (grouped categories, comma-separated items)
6. Professional Experience (reverse chronological)
7. Education
8. Publications / Portfolio / Extra (only if relevant to the role)

## ATS-safe layout
| Do | Don't |
|---|---|
| Single column | Multi-column body |
| Standard section titles | Clever titles ("My Journey") |
| Selectable text PDF / DOCX | Image-only or scanned PDF |
| Contact in body | Contact only in header/footer |
| Consistent dates ("Present") | "Current", vague ranges |
| Standard fonts (Calibri, Segoe, Arial) | Exotic display fonts for body |

Avoid: photos, icon glyphs, skill bars, text-in-shapes, tables used for layout, watermarks.

## Bullet formula
`Strong verb` + `what` + `with which tech` + `outcome/scale`

Examples of scale language (only when true): cadence, platforms covered, suite size, % improvement, peer-reviewed count.

## Dual style
- **Designed** — one restrained accent, light summary band, subtle AI chip; still parseable.
- **ATS-plain** — black text, white background, no fills/borders/gradients; tag becomes bold label + ":".

## Page fit (A4 default)
When overflowing by ~1 line:
1. Reduce differentiator padding / font / line-height
2. Reduce section `margin-top` and header padding
3. Shorten summary / AI paragraph wording (keep keywords)
4. Only then drop the weakest bullet

## Localization
- Narrative in the target language.
- Keep industry technical terms in English when that is the hiring-market norm.
- Full RTL support for Hebrew/Arabic (direction, borders, list padding, tag margins).

## Studio file map
```
cv_data.js      # all copy
cv_render.js    # buildCV + Word export helpers
cv_style.css    # Designed + .ats + print
CV_Studio.html  # UI + print
Generate_PDFs.* # headless Edge/Chrome print-to-PDF
_vN_backup/     # snapshots before major edits
PDF/            # generated PDFs
```

## Filename convention
`CV_<LastName>_<role>_<lang>[_ATS].pdf`  
Same for `.doc` / `.docx`.

## Revision protocol
1. Copy live sources → `_vN_backup/`
2. Apply factual + layout fixes in the data/CSS sources
3. Regenerate all exports
4. Note changelog for the user (what / why)
