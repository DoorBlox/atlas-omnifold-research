#!/usr/bin/env python3
"""Consolidate the existing ATLAS learning texts into a navigable Word handbook.

This only packages documentation; it never edits scientific inputs or results.
Use the primary runtime Python. Pandoc creates native editable Word equations.
"""
from __future__ import annotations

import argparse
import json
import posixpath
import re
import subprocess
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "docs/finish/2026-12-02"
BASE = "https://github.com/DoorBlox/atlas-omnifold-research/blob/ec2a216d0aa029543ceec633a99f6195cc254d3d/"


def links_absolute(text: str) -> str:
    def fix(m):
        label, target = m.group(1), m.group(2)
        if target.startswith(("http://", "https://", "#", "mailto:")):
            return m.group(0)
        path, sep, anchor = target.partition("#")
        full = posixpath.normpath(posixpath.join("docs/finish/2026-12-02", path))
        return f"[{label}]({BASE}{full}{sep}{anchor})"
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", fix, text)


def headings_down(text: str, amount: int = 1) -> str:
    return re.sub(r"^(#{1,5})( .+)$", lambda m: "#" * (len(m[1])+amount) + m[2], text, flags=re.M)


def strip_title(text: str) -> str:
    return text.split("\n", 1)[1].lstrip()


def narrative_tables(text: str) -> str:
    """Keep the decision map's full prose but avoid unreadable 5-column tables."""
    lines = text.splitlines()
    out, i = [], 0
    while i < len(lines):
        if lines[i].startswith("|") and i+1 < len(lines) and re.match(r"^\|\s*:?-", lines[i+1]):
            header = [x.strip() for x in lines[i].strip("|").split("|")]
            i += 2
            while i < len(lines) and lines[i].startswith("|"):
                cells = [x.strip() for x in lines[i].strip("|").split("|")]
                if len(cells) != len(header):
                    raise ValueError("Unexpected decision table structure")
                out += ["", "### " + cells[0], ""]
                for label, value in zip(header[1:], cells[1:]):
                    out += [f"**{label}:** {value}", ""]
                i += 1
            continue
        out.append(lines[i]); i += 1
    return "\n".join(out)


def write_merged() -> Path:
    guide = strip_title((DIR/"STUDY_GUIDE.md").read_text())
    decisions = narrative_tables(strip_title((DIR/"DECISION_MAP.md").read_text()))
    questions = strip_title((DIR/"DEFENSE_QUESTIONS.md").read_text())
    extra = strip_title((DIR/"LEARNING_WALKTHROUGHS.md").read_text())
    walkthrough, rest = extra.split("## Six additional questions for deeper understanding\n", 1)
    more_questions, glossary = rest.split("## A compact glossary for revision\n", 1)
    # Keep the practice checklist after the complete question bank.
    questions, checklist = questions.split("## Practice checklist\n", 1)
    front = """# ATLAS four cell learning and defence handbook

English study companion and oral defence practice

The completed study describes a fixed joint mass and multiplicity projection of released ATLAS weights and the sensitivity of its calculated precision to stated assumptions. The task now is to understand that result, explain the choices, and keep each conclusion within its evidence.

## Quick route through the handbook

**Begin with the core explanation and your own spoken answers.** This handbook consolidates the existing study guide, decision map and question bank. Its deeper material is a reference for weak areas and follow-up questions, not a script to deliver in full.

| Priority | What to do | Demonstrate before moving on |
| --- | --- | --- |
| 1 Core story | Read Part I sections 1–4. | Explain who measured the data, what you computed, and how the four cells work. |
| 2 Actual results | Read Part I sections 5–7. | Derive both marginal changes and explain why the uncertainty is conditional. |
| 3 Choices | Select relevant entries in Part II. | Give a benefit, an alternative and a limit for each important choice. |
| 4 Questions | Practise Part III aloud. | Answer in ordinary words before expanding to equations. |
| 5 Deep gaps | Use Part IV only where needed. | Work the examples and explain each symbol you use. |

**If only one study session remains:** prioritize questions 1–8, 12–16, 18–24 and 28–35, then rehearse the talk twice. Spend time fixing the answers you cannot explain rather than reading every historical report. These are preparation suggestions; actual talk and question timing remain unknown.

**Three statements to protect when paraphrasing:** real data use a shared nominal-generator reference; pseudodata use independently sampled known truth; changing the four source-correlation scenarios changes conditional precision while the reported central fractions stay fixed.

## Navigation

- [Part I Core understanding](#part-one)
- [Part II Decisions and alternatives](#part-two)
- [Part III Forty four defence questions](#part-three)
- [Part IV Worked explanations and glossary](#part-four)
- [Source and scope record](#source-record)

Word headings provide an additional navigation pane. Blue links open the source evidence at a fixed recovered repository revision. Teaching examples are explicitly distinguished from the actual frozen numbers.

"""
    merged = front + "# Part I Core understanding {#part-one}\n\n" + guide + "\n\n"
    merged += "# Part II Decisions and alternatives {#part-two}\n\n" + decisions + "\n\n"
    merged += "# Part III Forty four defence questions {#part-three}\n\n" + questions + "\n\n"
    merged += "## Further questions\n\n" + more_questions + "\n\n## Practice checklist\n\n" + checklist + "\n\n"
    merged += "# Part IV Worked explanations and glossary {#part-four}\n\n" + walkthrough + "\n\n## Compact glossary\n\n" + glossary
    merged += """

# Source and scope record {#source-record}

The scientific numerical baseline is the frozen four-cell release at repository revision `c7cf3b5acb8a981cf0a06bebb34d6b3c39081fce`. The recovered learning package was read at `ec2a216d0aa029543ceec633a99f6195cc254d3d`; its existing study guide, decision map and 38-question bank supply the main text. The added walkthroughs explain existing mathematics and source context; they do not change a release value or an analysis decision.

The current scientific states remain G5 PROVISIONAL, G8 UNVERIFIED, G11 ONE_KNOWN_TARGET_CASE, G12 UNVERIFIED and G15 NO-GO for calibrated generator inference. They mean that source mapping and dependence, full repeated-unfolding coverage and a unique validated joint uncertainty model have not been established. One known-target case and numerical consistency do not remove those limitations.

The original manuscript and its separately identified derivatives remain distinct. Preparing this handbook does not attest to author/adviser acceptance, personal mastery, a funding declaration or official submission. Use the actual author checklist for facts that only the author can supply.

Primary method context added for the walkthroughs was checked against [Andreassen et al. (2020)](https://arxiv.org/html/1911.09107v2) and the [ATLAS paper and reweighting appendix](https://arxiv.org/html/2405.20041v3). Mathematical examples are illustrative calculations stated in the text. Project-specific assertions link to the recorded code, audit or frozen table.
"""
    merged = links_absolute(merged)
    target = DIR/"LEARNING_HANDBOOK.md"
    target.write_text(merged, encoding="utf-8")
    return target


def font_style(style, size, bold=False):
    style.font.name = "Arial"
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.color.rgb = RGBColor(0,0,0)
    pf = style.paragraph_format
    pf.space_after = Pt(5)
    pf.line_spacing = 1.05


def reference_doc(path):
    # Start from Pandoc's own reference. A python-docx default lacks Pandoc's
    # Table/Compact styles and can make LibreOffice place table text outside
    # its cells. Retain the writer's style definitions, then set our typography.
    with path.open("wb") as handle:
        subprocess.run(["pandoc", "--print-default-data-file=reference.docx"],
                       stdout=handle, check=True)
    d = Document(path)
    named_styles = {style.name: style for style in d.styles}
    s = d.sections[0]
    s.page_width, s.page_height = Inches(8.2677), Inches(11.6929)
    s.top_margin, s.bottom_margin = Inches(.64), Inches(.65)
    s.left_margin = s.right_margin = Inches(.68)
    for name in ["Normal", "Body Text"]:
        font_style(named_styles[name], 11)
        named_styles[name].paragraph_format.space_after = Pt(4)
    font_style(named_styles["Title"], 24, True)
    font_style(named_styles["Subtitle"], 12)
    for name,size in [("Heading 1",18),("Heading 2",14),("Heading 3",12),("Heading 4",11)]:
        font_style(named_styles[name], size, True)
        named_styles[name].paragraph_format.space_before = Pt(
            14 if name == "Heading 1" else (8 if name in ("Heading 3", "Heading 4") else 10))
        named_styles[name].paragraph_format.keep_with_next = True
    d.save(path)


def cell_shading(cell, fill):
    pr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd"); sh.set(qn("w:fill"),fill); pr.append(sh)


def format_doc(path):
    d = Document(path)
    # Anchor sections inside their heading paragraphs. Pandoc's body-spanning
    # bookmarks can cause LibreOffice to misplace table text during import.
    body = d._element.body
    for child in list(body):
        if child.tag == qn("w:bookmarkEnd"):
            body.remove(child)
        elif child.tag == qn("w:bookmarkStart"):
            following = child.getnext()
            while following is not None and following.tag != qn("w:p"):
                following = following.getnext()
            body.remove(child)
            if following is not None:
                index = 1 if following.find(qn("w:pPr")) is not None else 0
                following.insert(index, child)
                end = OxmlElement("w:bookmarkEnd")
                end.set(qn("w:id"), child.get(qn("w:id")))
                following.append(end)
    for el in list(d.styles.element.iter(qn("w:pBdr"))) + list(d._element.iter(qn("w:pBdr"))):
        el.getparent().remove(el)
    for style in d.styles:
        if style.name == "Hyperlink":
            style.font.color.rgb = RGBColor.from_string("1D4E89")
            style.font.underline = True
    for p in d.paragraphs:
        if p.style.name == "Heading 1":
            p.paragraph_format.page_break_before = True
        if p.text == "Practice checklist":
            # A stand-alone rehearsal sheet keeps its final response prompt
            # with the checklist rather than orphaning it on an empty page.
            p.paragraph_format.page_break_before = True
        if p.style.name.startswith("Heading"):
            # Preserve heading numbers and mathematical meaning; remove decorative punctuation.
            for r in p.runs:
                r.font.color.rgb = RGBColor(0,0,0)
        p.paragraph_format.widow_control = True
    # Pandoc uses Heading 1 for the title in Markdown; give the first title Word's Title style.
    if d.paragraphs:
        d.paragraphs[0].style = d.styles["Title"]
        d.paragraphs[0].paragraph_format.page_break_before = False
        d.paragraphs[0].paragraph_format.space_after = Pt(8)
    for table in d.tables:
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        cols = len(table.columns)
        width = 6.9077
        if cols == 2: widths = [2.15, width-2.15]
        elif cols == 3: widths = [1.6,2.45,width-4.05]
        elif cols == 4: widths = [2.5,1.47,1.47,width-5.44]
        elif cols == 5: widths = [1.25,1.45,1.45,1.45,width-5.6]
        else: widths = [width/cols]*cols
        for col,w in zip(table.columns,widths): col.width = Inches(w)
        pr = table._tbl.tblPr
        borders = OxmlElement("w:tblBorders")
        for edge in ["top","left","bottom","right","insideH","insideV"]:
            b = OxmlElement("w:"+edge); b.set(qn("w:val"),"single"); b.set(qn("w:sz"),"4"); b.set(qn("w:color"),"D9D9D9"); borders.append(b)
        pr.append(borders)
        for ri,row in enumerate(table.rows):
            trpr = row._tr.get_or_add_trPr()
            cs = OxmlElement("w:cantSplit"); trpr.append(cs)
            if ri == 0:
                rep=OxmlElement("w:tblHeader"); trpr.append(rep)
            for ci,cell in enumerate(row.cells):
                cell.width = Inches(widths[ci])
                cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
                cpr=cell._tc.get_or_add_tcPr()
                margins=OxmlElement("w:tcMar")
                for edge,v in [("top","65"),("bottom","65"),("left","80"),("right","80")]:
                    e=OxmlElement("w:"+edge); e.set(qn("w:w"),v); e.set(qn("w:type"),"dxa"); margins.append(e)
                cpr.append(margins)
                cell_shading(cell,"DEE7EF" if ri==0 else ("F5F7F9" if ri%2==0 else "FFFFFF"))
                for p in cell.paragraphs:
                    p.paragraph_format.space_after=Pt(1)
                    p.paragraph_format.space_before=Pt(1)
                    p.paragraph_format.line_spacing=1.02
                    p.paragraph_format.keep_with_next=False
                    for r in p.runs:
                        r.font.size=Pt(10)
                        if ri==0: r.font.bold=True
    # A page number is useful in a long study manual; no decorative page header.
    for section in d.sections:
        footer = section.footer.paragraphs[0]
        footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        fld=OxmlElement("w:fldSimple"); fld.set(qn("w:instr"),"PAGE")
        footer._p.append(fld)
    d.core_properties.title="ATLAS four cell learning and defence handbook"
    d.core_properties.subject="English study companion and oral defence practice"
    d.core_properties.author=""
    d.core_properties.comments=""
    d.save(path)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    args.out.parent.mkdir(parents=True,exist_ok=True)
    source=write_merged()
    ref=args.out.parent/"learning_handbook_reference.docx"
    reference_doc(ref)
    subprocess.run(["pandoc",str(source),"--from=markdown+tex_math_single_backslash","--to=docx","--reference-doc="+str(ref),"--output="+str(args.out)],check=True)
    format_doc(args.out)
    import zipfile, hashlib
    with zipfile.ZipFile(args.out) as z:
        xml=z.read("word/document.xml")
    proof={"source":str(source.relative_to(ROOT)),"output":args.out.name,"sha256":hashlib.sha256(args.out.read_bytes()).hexdigest(),"bytes":args.out.stat().st_size,"native_math_blocks":xml.count(b"<m:oMath>"),"source_words":len(source.read_text().split()),"questions":44,"scientific_release_changed":False,"render_review":"PENDING"}
    (args.out.parent/"ATLAS_Defence_and_Learning_Guide_build.json").write_text(json.dumps(proof,indent=2)+"\n")
    print(json.dumps(proof,indent=2))


if __name__=="__main__": main()
