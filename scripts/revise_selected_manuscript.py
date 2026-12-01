#!/usr/bin/env python3
"""Build the dated, separately identified review copy from the exact author original.

This changes prose and one plotted derivative, never the frozen numerical release.
Requires python-docx, lxml and matplotlib; rendering is a separate human QA step.
"""
from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE
from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
PARENT = ROOT / "manuscripts/current/ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx"
PARENT_SHA = "e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62"
REVIEW = ROOT / "docs/reviews/2026-12-02-manuscript"
OUTPUT = ROOT / "manuscripts/revisions/2026-12-02/ATLAS_Four_Cell_Reviewed_2026-12-02.docx"
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
      "m": "http://schemas.openxmlformats.org/officeDocument/2006/math"}
BASE = "b7551bfae7e2c17b87a78bd1ece25007f3a58618"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def visible(p) -> str:
    return "".join(p.xpath(".//w:t/text()"))


def plain_run(text: str, *, italic=False, subscript=False):
    r = OxmlElement("w:r")
    if italic or subscript:
        props = OxmlElement("w:rPr")
        if italic:
            props.append(OxmlElement("w:i"))
        if subscript:
            sub = OxmlElement("w:vertAlign")
            sub.set(qn("w:val"), "subscript")
            props.append(sub)
        r.append(props)
    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = text
    r.append(t)
    return r


def rich_runs(text: str):
    # Format only newly written mathematical symbols. Existing runs remain intact.
    pattern = re.compile(r"\b(?:g_[pq]|V_(?:pp|qq|pq)|R|D|L|T|p|q)\b|Δ[DL]")
    cursor = 0
    for match in pattern.finditer(text):
        if match.start() > cursor:
            yield plain_run(text[cursor:match.start()])
        token = match.group()
        if "_" in token:
            base, sub = token.split("_")
            yield plain_run(base, italic=True)
            yield plain_run(sub, subscript=True)
        elif token.startswith("Δ"):
            yield plain_run("Δ")
            yield plain_run(token[1:], italic=True)
        else:
            yield plain_run(token, italic=True)
        cursor = match.end()
    if cursor < len(text):
        yield plain_run(text[cursor:])


def replace_exact(p, old: str, new: str):
    """Replace a unique span while preserving surrounding styled text and math."""
    original = visible(p)
    if original.count(old) != 1:
        raise ValueError(f"Expected unique span: {old!r}")
    start = original.index(old)
    stop = start + len(old)
    nodes = p.xpath(".//w:t")
    cursor = 0
    affected = []
    for node in nodes:
        text = node.text or ""
        end = cursor + len(text)
        if end > start and cursor < stop:
            affected.append((node, cursor, end, text))
        cursor = end
    first, left, _, first_text = affected[0]
    last, last_left, _, last_text = affected[-1]
    prefix = first_text[:start-left]
    suffix = last_text[stop-last_left:]
    first_run = first.getparent()
    if first_run.getparent() is not p:
        raise ValueError("Unexpected nested text; inspect before modifying")
    for node, *_ in affected:
        node.text = ""
        node.set(qn("xml:space"), "preserve")
    first.text = prefix
    insert_at = p.index(first_run) + 1
    for run in rich_runs(new):
        p.insert(insert_at, run)
        insert_at += 1
    if last is first:
        tail = copy.deepcopy(first_run)
        tail.xpath(".//w:t")[0].text = suffix
        tail.xpath(".//w:t")[0].set(qn("xml:space"), "preserve")
        p.insert(insert_at, tail)
    else:
        last.text = suffix
    assert visible(p) == original.replace(old, new, 1)


def hyperlink(p, text: str, url: str):
    rel = p.part.relate_to(url, RELATIONSHIP_TYPE.HYPERLINK, is_external=True)
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"), rel)
    run = plain_run(text)
    props = OxmlElement("w:rPr")
    style = OxmlElement("w:rStyle")
    style.set(qn("w:val"), "Hyperlink")
    props.append(style)
    run.insert(0, props)
    link.append(run)
    p._p.append(link)


def figure2(outdir: Path) -> dict:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import MultipleLocator
    paths = [ROOT / "results/four-cell-v1/tables/joint_cells.csv",
             ROOT / "results/four-cell-v1/tables/marginal_association.csv"]
    with paths[0].open(newline="") as stream:
        cells = list(csv.DictReader(stream))
    with paths[1].open(newline="") as stream:
        marginals = list(csv.DictReader(stream))
    outdir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                         "svg.fonttype": "none", "svg.hashsalt": "atlas-manuscript-20261202"})
    fig, axes = plt.subplots(2, 1, figsize=(10.6, 7.6), sharex=True, sharey=True)
    fig.subplots_adjust(left=.105, right=.985, top=.9, bottom=.09, hspace=.24)
    fig.suptitle("Signed four-cell and marginal differences", fontsize=15, fontweight="bold", y=.965)
    labels = ["LL", "LH", "HL", "HH", "Mass low", "Tracks low"]
    plotted = {}
    for ax, sample, color, title in zip(
        axes, ["real", "pseudo"], ["#1e536a", "#ad5b36"],
        ["Real unfolded − shared nominal generator", "Unfolded pseudodata − independent truth"]
    ):
        by_cell = {r["cell"]: float(r["delta_percentage_points"]) for r in cells if r["sample"] == sample}
        by_marginal = {r["observable"]: float(r["difference"]) * 100 for r in marginals if r["sample"] == sample}
        values = [by_cell[k] for k in labels[:4]] + [by_marginal["mass_low"], by_marginal["multiplicity_low"]]
        plotted[sample] = dict(zip(labels, values))
        bars = ax.bar(range(6), values, color=[color] * 4 + ["#6c8fa0"] * 2, width=.68, zorder=3)
        ax.set_title(title, loc="left", fontsize=12, fontweight="bold", color="#173042", pad=8)
        ax.set_ylim(-3.0, 2.0)
        ax.set_ylabel("Difference (percentage points)")
        ax.yaxis.set_major_locator(MultipleLocator(1.0))
        ax.grid(axis="y", color="#e5e7eb", zorder=0)
        ax.axhline(0, color="#173042", linewidth=.9, zorder=4)
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_xticks(range(6), labels)
        for rect, value in zip(bars, values):
            label_y = value + (.1 if value >= 0 else -.1)
            assert -3 < label_y < 2
            ax.text(rect.get_x()+rect.get_width()/2, label_y, f"{value:+.2f}",
                    ha="center", va="bottom" if value >= 0 else "top", fontsize=10, color="#173042")
    png = outdir / "figure2_signed_differences.png"
    svg = outdir / "figure2_signed_differences.svg"
    fig.savefig(png, dpi=220, metadata={"Software": "ATLAS manuscript review derivative 2026-12-02"})
    fig.savefig(svg, metadata={"Date": None, "Creator": "ATLAS manuscript review derivative 2026-12-02"})
    svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines()) + "\n")
    plt.close(fig)
    return {"change": "Extend both panels to -3 percentage points; retain all 12 source values and comparator order",
            "inputs": {str(p.relative_to(ROOT)): sha(p.read_bytes()) for p in paths},
            "outputs": {p.name: sha(p.read_bytes()) for p in [png, svg]},
            "plotted_values_percentage_points": plotted, "axis_limits": [-3.0, 2.0],
            "matplotlib_version": matplotlib.__version__}


def stable_zip(path: Path):
    with ZipFile(path) as source:
        parts = {name: source.read(name) for name in source.namelist()}
    with ZipFile(path, "w", ZIP_DEFLATED) as target:
        for name, data in sorted(parts.items()):
            info = ZipInfo(name, date_time=(2026, 12, 2, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o600 << 16
            target.writestr(info, data)


def verify(parent: Path, candidate: Path) -> dict:
    with ZipFile(parent) as old, ZipFile(candidate) as new:
        a = etree.fromstring(old.read("word/document.xml"))
        b = etree.fromstring(new.read("word/document.xml"))
        canonical = lambda node: etree.tostring(node, method="c14n")
        table_a = [canonical(t) for t in a.findall("w:body/w:tbl", NS)]
        table_b = [canonical(t) for t in b.findall("w:body/w:tbl", NS)]
        assert table_a == table_b and len(table_a) == 3, "Word table XML changed"
        maths_a = [canonical(m) for m in a.findall(".//m:oMath", NS)]
        maths_b = [canonical(m) for m in b.findall(".//m:oMath", NS)]
        assert maths_a == maths_b and len(maths_a) == 1, "Native equation changed"
        media = [n for n in old.namelist() if n.startswith("word/media/")]
        assert len(media) == 4
        for name in media:
            if name != "word/media/image2.png":
                assert old.read(name) == new.read(name), f"Unintended image edit: {name}"
        assert old.read("word/media/image2.png") != new.read("word/media/image2.png")
        old_refs = [canonical(p) for p in a.findall("w:body/w:p", NS)[98:112]]
        new_ps = b.findall("w:body/w:p", NS)
        new_refs = [canonical(p) for p in new_ps[-14:]]
        assert old_refs == new_refs, "Original reference entries changed"
        assert not b.findall(".//w:ins", NS) and not b.findall(".//w:del", NS)
    manifest = json.loads((ROOT / "results/four-cell-v1/manifest.json").read_text())
    pinned = manifest.get("sha256", manifest.get("files"))
    if not isinstance(pinned, dict):
        raise ValueError("Inspect frozen manifest schema")
    for relative, expected in pinned.items():
        if isinstance(expected, dict):
            expected = expected["sha256"]
        assert sha((ROOT / "results/four-cell-v1" / relative).read_bytes()) == expected
    return {"original_sha256": sha(parent.read_bytes()), "candidate_sha256": sha(candidate.read_bytes()),
            "original_bytes": parent.stat().st_size, "candidate_bytes": candidate.stat().st_size,
            "unchanged_word_tables": 3, "unchanged_native_OMML_objects": 1,
            "unchanged_other_figures": 3, "replaced_figure": 2, "unchanged_reference_entries": 14,
            "frozen_payload_hashes_verified": len(pinned),
            "render_status": "SEPARATE_VISUAL_QA_REQUIRED", "author_acceptance": "PENDING"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--artifacts-dir", type=Path,
                        help="Fresh audit-output directory; defaults beside the new DOCX")
    args = parser.parse_args()
    output = args.output.resolve()
    assert sha(PARENT.read_bytes()) == PARENT_SHA, "Wrong author source"
    assert output != PARENT.resolve(), "Never overwrite the author original"
    assert output.suffix == ".docx"
    if output.exists():
        raise FileExistsError("Use a fresh output path; preserve previously reviewed candidates")
    artifacts = (args.artifacts_dir or output.parent / (output.stem + "_audit")).resolve()
    if artifacts.exists():
        raise FileExistsError("Use a fresh artifacts directory; preserve existing review evidence")
    edits = json.loads((REVIEW / "edits.json").read_text())
    assert edits["source_sha256"] == PARENT_SHA
    doc = Document(PARENT)
    paragraphs = list(doc.paragraphs)
    assert len(paragraphs) == 112
    ledger = []
    for item in edits["changes"]:
        p = paragraphs[int(item["paragraph"][1:])]
        before = visible(p._p)
        if item["operation"] == "replace_exact_span":
            replace_exact(p._p, item["old"], item["new"])
        elif item["operation"] == "append_sentence":
            for run in rich_runs(" " + item["new"]):
                p._p.append(run)
        else:
            raise ValueError("Unresolved edit operation: " + item["operation"])
        ledger.append({**item, "before_paragraph": before, "after_paragraph": visible(p._p)})
    extra = doc.add_paragraph()
    paragraphs[94]._p.addnext(extra._p)
    extra.add_run("Source-specific covariance conventions refer to CERN’s public ")
    hyperlink(extra, "multifold_util.py", "https://gitlab.cern.ch/atlas-physics/public/sm-z-jets-omnifold-2024/-/raw/master/multifold_util.py")
    extra.add_run(". The file’s full SHA-256, the reviewed functions and the limits of their two-dimensional extension are documented in the ")
    hyperlink(extra, "pinned source-code audit", f"https://github.com/DoorBlox/atlas-omnifold-research/blob/{BASE}/docs/PHASE7_PRIMARY_SOURCE_COVARIANCE_AUDIT.md")
    extra.add_run(". This audit identifies the inspected code by content hash because the upstream master branch can change.")
    ledger.append({"paragraph": "P094A", "operation": "insert_source_paragraph", "new": extra.text,
                   "reason": "Cite primary software and its exact inspected content without inventing a publication year"})
    provenance = figure2(artifacts / "figures")
    figure_part = doc.part.related_parts[doc.inline_shapes[1]._inline.graphic.graphicData.pic.blipFill.blip.embed]
    assert str(figure_part.partname) == "/word/media/image2.png"
    figure_part._blob = (artifacts / "figures/figure2_signed_differences.png").read_bytes()
    # Preserve the original layout dimensions and all other figures.
    doc.core_properties.subject = "Focused scientific and citation revision of the verified author manuscript"
    doc.core_properties.comments = "Parent SHA-256 " + PARENT_SHA
    doc.core_properties.modified = datetime(2026, 12, 2, tzinfo=timezone.utc)
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output)
    stable_zip(output)
    verification = verify(PARENT, output)
    (artifacts / "edit_ledger.json").write_text(json.dumps(ledger, indent=2, ensure_ascii=False) + "\n")
    (artifacts / "figure2_provenance.json").write_text(json.dumps(provenance, indent=2, ensure_ascii=False) + "\n")
    (artifacts / "structural_verification.json").write_text(json.dumps(verification, indent=2) + "\n")
    print(json.dumps(verification, indent=2))


if __name__ == "__main__":
    main()
