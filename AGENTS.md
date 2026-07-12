# AGENTS.md

## Cursor Cloud specific instructions

### What this repo is
This repository is **content only** — it ships reusable AI-assistant configuration
(an agent persona + a skill/workflow) for building ATS-optimized CVs with Cursor and
GitHub Copilot. See `README.md` for the layout.

- `cursor/agents/cv-creator.md`, `cursor/skills/cv-creator/{SKILL.md,reference.md}` — Cursor agent + skill.
- `copilot/agents/cv-creator-agent.chatmode.md`, `copilot/skills/cv-creator.prompt.md` — Copilot chat mode + prompt.

### No build / test / lint / run system
There is **no application, package manager, dependency, or build/test/lint pipeline** here
(no `package.json`, lockfiles, Makefile, CI, or `.env`). The update script is intentionally a
no-op — there is nothing to install. Do not add a toolchain unless the task explicitly asks for one.

### How to "run" the product (exercise the skill)
The skill's core functionality is to **generate a self-contained CV "studio"** (plain
`cv_data.js` + `cv_render.js` + `cv_style.css` + `CV_Studio.html`) inside a *target* project;
none of those generated files live in this repo (by design). To verify the skill works end to end,
follow `cursor/skills/cv-creator/SKILL.md` to produce the studio in a scratch directory and open
`CV_Studio.html` in a browser. The studio is dependency-free static HTML/JS/CSS — no server or
build step is required; PDF export uses the browser's native print-to-PDF.
