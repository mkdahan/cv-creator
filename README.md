# CV Creator — Agent + Skill

Reusable **agent** and **skill** for building professional, ATS-optimized CVs/resumes
with AI coding assistants (**Cursor** and **GitHub Copilot / VS Code**).

No personal biography is included — bring your own source CV and facts.

## What you get

| Piece | Purpose |
|---|---|
| **CV Creator Agent** | Persona: intake → truth audit → role-tailor → design → export → fit-check |
| **CV Creator Skill** | Step-by-step workflow for multi-role × multi-language CVs, PDF + Word |
| **Design reference** | ATS checklist, bullet formula, A4 fit protocol, studio file map |

## Install

### Cursor
Copy into a project (or your user skills folder):

```
your-project/
└── .cursor/
    ├── agents/cv-creator.md
    └── skills/cv-creator/
        ├── SKILL.md
        └── reference.md
```

Then ask: *"Use the cv-creator skill to redesign my CV for X roles in EN and HE."*

### GitHub Copilot (VS Code)
Copy into `.github/` (or open the `copilot/` folder as reference):

```
.github/
├── agents/cv-creator-agent.chatmode.md      # or chatmodes/
└── prompts/cv-creator.prompt.md             # skill as prompt
```

Exact Copilot folder names vary by VS Code Copilot version — place the `.chatmode.md` /
`.prompt.md` files where your Copilot customizations live, then invoke the CV Creator chat mode
or run the prompt.

## How to use (prompt examples)

```
Use the CV Creator agent. Source: ./old-cv.pdf
Roles: Hardware Engineer, Materials Engineer, General
Languages: English + Hebrew
Exports: PDF (Designed + ATS-plain) and Word
Include a short Agentic AI differentiator section based only on what I describe below: …
Do not invent any experience I did not confirm.
```

```
Revise the HW Hebrew CV: remove any "led trainings" claim;
add X-injection/X-verification to Pre-Si bullets and Skills;
tighten the AI section so it fits one A4; snapshot v1 first.
```

## Design principles baked in

- **Accuracy first** — never invent leadership, metrics, or tools
- **ATS-safe** — single column, standard headers, no icons/photos/skill-bars
- **Dual style** — Designed (subtle accent) + ATS-plain (black/white)
- **Maintainable studio** — `cv_data.js` + renderer + CSS + Studio HTML + headless PDF
- **Fit protocol** — compress highlight spacing before cutting substance
- **Version snapshots** — `_vN_backup/` before "make it more perfect" passes
- **Localization** — RTL-aware; keep English technical terms when that is the hiring norm

## Repo layout

```
cv-creator/
├── README.md
├── LICENSE
├── cursor/
│   ├── agents/cv-creator.md
│   └── skills/cv-creator/
│       ├── SKILL.md
│       └── reference.md
└── copilot/
    ├── agents/cv-creator-agent.chatmode.md
    └── skills/cv-creator.prompt.md
```

## License

MIT — use freely, adapt for your team, no warranty.
