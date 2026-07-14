#!/usr/bin/env python3
"""Build professional CV .docx files from per-person JSON data.

Designed for creating many CVs (one folder per friend) with a shared, clean
design. Supports Hebrew / RTL out of the box.

Usage:
    python studio/build_docx.py                 # build every person in people/
    python studio/build_docx.py hadas           # build only people/hadas
    python studio/build_docx.py hadas dana ...   # build a specific subset

Data lives in   people/<slug>/data.json
Output goes to  output/<slug>/CV_<Name>_<slug>.docx

The generator never invents content: it renders exactly what is in data.json.
Anything wrapped in guillemets like «...» is a placeholder you still need to fill.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import Pt, RGBColor, Mm

ROOT = Path(__file__).resolve().parent.parent
PEOPLE_DIR = ROOT / "people"
OUTPUT_DIR = ROOT / "output"

ACCENT = RGBColor(0x1F, 0x3A, 0x5F)  # restrained dark-navy accent
MUTED = RGBColor(0x55, 0x55, 0x55)
INK = RGBColor(0x1A, 0x1A, 0x1A)


# --------------------------------------------------------------------------- #
# Low-level RTL / styling helpers (python-docx has no direct RTL API).
# --------------------------------------------------------------------------- #
def _set_par_rtl(paragraph, rtl: bool) -> None:
    p_pr = paragraph._p.get_or_add_pPr()
    bidi = p_pr.find(qn("w:bidi"))
    if rtl and bidi is None:
        p_pr.append(OxmlElement("w:bidi"))
    elif not rtl and bidi is not None:
        p_pr.remove(bidi)


def _set_run_rtl(run, rtl: bool) -> None:
    r_pr = run._r.get_or_add_rPr()
    for tag in ("w:rtl", "w:cs"):
        el = r_pr.find(qn(tag))
        if el is None and rtl:
            r_pr.append(OxmlElement(tag))


def _set_run_fonts(run, font_name: str) -> None:
    run.font.name = font_name
    r_pr = run._r.get_or_add_rPr()
    r_fonts = r_pr.find(qn("w:rFonts"))
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.append(r_fonts)
    # Ensure Hebrew (complex-script) text also uses the chosen font.
    for attr in ("w:ascii", "w:hAnsi", "w:cs"):
        r_fonts.set(qn(attr), font_name)


def _bottom_border(paragraph, color="1F3A5F", size="6") -> None:
    p_pr = paragraph._p.get_or_add_pPr()
    p_bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), size)
    bottom.set(qn("w:space"), "2")
    bottom.set(qn("w:color"), color)
    p_bdr.append(bottom)
    p_pr.append(p_bdr)


class CVBuilder:
    def __init__(self, data: dict):
        self.data = data
        self.rtl = data.get("dir", "ltr") == "rtl"
        self.font = data.get("font", "David" if self.rtl else "Calibri")
        self.doc = Document()
        self._setup_page()

    def _setup_page(self):
        section = self.doc.sections[0]
        section.top_margin = Mm(15)
        section.bottom_margin = Mm(15)
        section.left_margin = Mm(16)
        section.right_margin = Mm(16)
        normal = self.doc.styles["Normal"]
        normal.font.name = self.font
        normal.font.size = Pt(10.5)
        normal.font.color.rgb = INK

    def _par(self, align=None, space_before=0.0, space_after=2.0):
        p = self.doc.add_paragraph()
        _set_par_rtl(p, self.rtl)
        if align is not None:
            p.alignment = align
        elif self.rtl:
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        pf = p.paragraph_format
        pf.space_before = Pt(space_before)
        pf.space_after = Pt(space_after)
        pf.line_spacing = 1.12
        return p

    def _run(self, p, text, *, bold=False, italic=False, size=10.5,
             color=INK):
        r = p.add_run(text)
        r.bold = bold
        r.italic = italic
        r.font.size = Pt(size)
        r.font.color.rgb = color
        _set_run_fonts(r, self.font)
        _set_run_rtl(r, self.rtl)
        return r

    # ---- sections -------------------------------------------------------- #
    def add_header(self):
        name = self.data.get("name", "")
        title = self.data.get("title", "")
        p = self._par(align=WD_ALIGN_PARAGRAPH.CENTER, space_after=1.0)
        self._run(p, name, bold=True, size=22, color=ACCENT)
        if title:
            p = self._par(align=WD_ALIGN_PARAGRAPH.CENTER, space_after=3.0)
            self._run(p, title, bold=True, size=12.5, color=INK)

        contact = self.data.get("contact", {})
        parts = [contact.get(k) for k in ("phone", "email", "location", "links")]
        parts = [x for x in parts if x]
        if parts:
            p = self._par(align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4.0)
            self._run(p, "  |  ".join(parts), size=9.5, color=MUTED)

    def add_heading(self, text):
        p = self._par(space_before=8.0, space_after=3.0)
        self._run(p, text, bold=True, size=12, color=ACCENT)
        _bottom_border(p)

    def add_summary(self, text):
        self.add_heading(self.data.get("labels", {}).get("summary", "תמצית"))
        p = self._par(space_after=3.0)
        self._run(p, text)

    def add_bullet(self, text):
        p = self._par(space_after=1.0)
        pf = p.paragraph_format
        if self.rtl:
            pf.right_indent = Pt(12)
        else:
            pf.left_indent = Pt(12)
        self._run(p, ("• " if not self.rtl else "• ") + text)

    def add_experience(self, items):
        for it in items:
            head = it.get("role", "")
            org = it.get("org", "")
            line = " — ".join([x for x in (head, org) if x])
            p = self._par(space_before=3.0, space_after=0.0)
            self._run(p, line, bold=True, size=10.8)
            dates = it.get("dates")
            if dates:
                self._run(p, "   " + dates, italic=True, size=9.5, color=MUTED)
            for b in it.get("bullets", []):
                self.add_bullet(b)

    def add_education(self, items):
        for it in items:
            p = self._par(space_before=2.0, space_after=1.0)
            deg = it.get("degree", "")
            org = it.get("org", "")
            line = " — ".join([x for x in (deg, org) if x])
            self._run(p, line, bold=True, size=10.8)
            dates = it.get("dates")
            if dates:
                self._run(p, "   " + dates, italic=True, size=9.5, color=MUTED)
            note = it.get("note")
            if note:
                np = self._par(space_after=1.0)
                self._run(np, note, size=10)

    def add_skills(self, items):
        for it in items:
            p = self._par(space_after=1.0)
            group = it.get("group")
            if group:
                self._run(p, group + ": ", bold=True, color=ACCENT)
            self._run(p, it.get("items", ""))

    def add_plain(self, items):
        for it in items:
            self.add_bullet(it) if isinstance(it, str) else None

    def build(self):
        self.add_header()
        if self.data.get("summary"):
            self.add_summary(self.data["summary"])
        for sec in self.data.get("sections", []):
            self.add_heading(sec.get("heading", ""))
            stype = sec.get("type", "plain")
            items = sec.get("items", [])
            if stype == "experience":
                self.add_experience(items)
            elif stype == "education":
                self.add_education(items)
            elif stype == "skills":
                self.add_skills(items)
            else:
                self.add_plain(items)
        return self.doc


def slugify_name(name: str) -> str:
    # Keep last token (family name) if latinizable, else fall back to slug.
    return "".join(c for c in name if c.isalnum() or c in " _-").strip().replace(" ", "_")


def build_person(slug: str) -> Path:
    data_path = PEOPLE_DIR / slug / "data.json"
    if not data_path.exists():
        raise FileNotFoundError(f"No data file: {data_path}")
    data = json.loads(data_path.read_text(encoding="utf-8"))
    doc = CVBuilder(data).build()
    out_dir = OUTPUT_DIR / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    fname = f"CV_{slugify_name(data.get('name', slug))}_{slug}.docx"
    out_path = out_dir / fname
    doc.save(str(out_path))
    return out_path


def main(argv):
    if argv:
        slugs = argv
    else:
        slugs = sorted(
            p.name for p in PEOPLE_DIR.iterdir()
            if p.is_dir() and not p.name.startswith("_")
            and (p / "data.json").exists()
        )
    if not slugs:
        print("No people found in people/. Add people/<slug>/data.json.")
        return 1
    for slug in slugs:
        out = build_person(slug)
        print(f"✔ {slug:12s} -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
