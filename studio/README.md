# CV Studio — many CVs, one clean design (→ .docx)

Generate professional `.docx` CVs for lots of people from small JSON data files.
Each person gets their own folder; the shared generator applies one consistent,
recruiter-friendly design (single column, ATS-safe, Hebrew/RTL supported).

## Layout

```
people/
├── _template/data.json     # copy this to start a new person
└── <slug>/data.json        # one folder per friend (e.g. people/hadas/)
studio/
├── build_docx.py           # JSON -> .docx generator
└── requirements.txt        # python-docx
output/                     # generated .docx (git-ignored)
```

## Setup (once)

```bash
pip install -r studio/requirements.txt
```

## Add a friend

```bash
cp -r people/_template people/<slug>
# edit people/<slug>/data.json with their REAL facts only
python studio/build_docx.py <slug>
```

The `.docx` lands in `output/<slug>/CV_<Name>_<slug>.docx`.

## Build everyone at once

```bash
python studio/build_docx.py
```

## Data schema (`data.json`)

| Field | Meaning |
|---|---|
| `dir` | `"rtl"` for Hebrew/Arabic, `"ltr"` for English |
| `font` | body font (default `David` for RTL, `Calibri` for LTR) |
| `name`, `title` | header name + target role line |
| `contact` | `phone`, `email`, `location`, `links` |
| `summary` | 2–4 line professional summary |
| `sections[]` | ordered sections; `type` is `experience` / `education` / `skills` / `plain` |

## Accuracy rule (important)

The generator renders **exactly** what is in `data.json` — it never invents
content. Anything wrapped in guillemets like `«...»` is a placeholder you must
replace with real facts (or delete). Never add employers, dates, titles, or
software a person does not actually have.
