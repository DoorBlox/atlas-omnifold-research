#!/usr/bin/env python3
"""Prepare a complete KTI assessment draft from the separately reviewed DOCX.

No science calculation or frozen input is changed. Render QA is deliberately
separate from structural preservation. Run with the document runtime Python.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from zipfile import ZipFile

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor
from lxml import etree

from revise_selected_manuscript import replace_exact, stable_zip

ROOT = Path(__file__).resolve().parents[1]
PARENT = ROOT / 'manuscripts/revisions/2026-12-02/ATLAS_Four_Cell_Reviewed_2026-12-02.docx'
EXPECTED = '07ed04929173747a10b86015fa1a303238a76cecf29cfe0c54d43cbb643664a6'
ORIGINAL = ROOT / 'manuscripts/current/ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx'
ORIGINAL_SHA = 'e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62'
DEST = ROOT / 'manuscripts/revisions/2026-12-02-finish'
AUDIT = ROOT / 'docs/finish/2026-12-02'
NS = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
      'm': 'http://schemas.openxmlformats.org/officeDocument/2006/math',
      'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


# Indices refer to the 113 direct body paragraphs of the reviewed parent.
# Each operation is limited to an exact uniquely matched span.
EDITS = [
    (5, 'A detector measures the properties of reconstructed particles; however, the particle level jet distribution can be obtained from the reconstructed particle property distributions by correcting them for detector acceptance, particle selection and resolution effects. Unfolding is the tool that makes possible the link between the reconstructed particle property distributions and the particle level jet distribution.',
     'A detector records reconstructed particles whose measured properties are affected by acceptance, selection and resolution. Unfolding estimates a particle-level distribution by correcting for those detector effects.',
     'What is unfolding, and why is it needed?', 'Introduction', 'Clarify the opening definition without adding a new method claim.'),
    (6, 'The use of unbinned unfolded event weights allows us to create a similar summary.',
     'Unbinned unfolded event weights allow us to construct this summary after the measurement has been released.',
     'Why can this study reuse the published measurement?', 'Introduction', 'Make the downstream use explicit.'),
    (9, 'A 4-cell table', 'A four-cell table',
     'What does the table represent?', 'Introduction', 'Use consistent terminology.'),
    (9, 'Two of those are low mass and low multiplicity marginal distributions, and the third is an association coordinate.',
     'Two of those are the low-mass and low-multiplicity marginal fractions, and the third is an association coordinate.',
     'How many independent summaries does a normalized four-cell table contain?', 'Introduction', 'The two coordinates are fractions, not entire marginal distributions.'),
    (11, 'I answer two questions.', 'This study answers two questions.',
     'What questions does the study answer?', 'Introduction', 'Keep the research-question framing consistent with the abstract.'),
    (14, 'The analysis begins with the products of particle-level events which were part of the ATLAS 2024 Z+jets unbinned measurement',
     'The analysis begins with the released particle-level event records from the ATLAS 2024 Z+jets unbinned measurement',
     'What are the actual source data?', 'Methods', 'Replace an ambiguous description of the input.'),
    (15, 'We are using archived weighted sums', 'We use archived weighted sums',
     'Which records were used to calculate the results?', 'Methods', 'Describe the completed analysis directly.'),
    (16, 'If we wanted to calculate the absolute cell cross sections, we would need to find an appropriate matching factor for the selected sample, however, our goal is to estimate the normalized shape function.',
     'Absolute cell cross sections would require the normalization for this selected sample. The present analysis reports its normalized shape.',
     'What population and normalization do the reported fractions describe?', 'Methods', 'Clarify the distinction between a selected shape and an absolute cross section.'),
    (22, 'The two marginals will allow a second association coordinate.',
     'The two marginals also allow a second association coordinate.',
     'How is the binary-indicator covariance defined?', 'Methods', 'Remove future tense from a completed calculation.'),
    (22, 'We can calculate ΔD from the reported fractions', 'We calculate ΔD from the reported fractions',
     'How is the association contrast computed?', 'Methods', 'Describe the reported calculation as completed.'),
    (23, 'For each positive fraction, the condition that L=0 can be expressed as:',
     'When all four fractions are positive, the condition that L=0 can be expressed as:',
     'When is the log-odds expression defined?', 'Methods', 'State the positivity condition for the entire table.'),
    (23, 'Each of the statistics (T) will be evaluated', 'Each statistic (T) is evaluated',
     'How is an unfolded-minus-reference contrast defined?', 'Methods', 'Use direct method wording.'),
    (34, 'The four bins of the alternative are considered as four separate nuisance components prior to applying a common shape normalization.',
     'The four-bin alternative treats the signed shift in each count bin as a separate nuisance component before applying the common shape normalization.',
     'What distinguishes full and four-bin source models?', 'Methods', 'Explain the count-level alternative without implying independent normalized fractions.'),
    (36, 'In addition to releasing the public data, the authors have released one unfolded pseudodata sample with a defined target distribution.',
     'ATLAS also released one unfolded pseudodata sample with a defined target distribution.',
     'Who supplied the known-target comparison?', 'Methods', 'Identify the experimental source and distinguish it from the student author.'),
    (40, 'the difference between the unfolded-minus-reference sums equals zero.',
     'the four unfolded-minus-reference cell contrasts sum to zero.',
     'What does normalization imply for the cell contrasts?', 'Results', 'Correct an awkward expression while preserving the numerical identity.'),
    (55, 'The reproducibility calculations can be found with joint_cells.csv in the association audit code on the repository.',
     'The calculation is implemented in src/joint_association_audit.py in the repository.',
     'Where can the association calculation be checked?', 'Results', 'Give the exact existing public code path.'),
    (68, 'This provides a way to check if the chosen selections and projections behave correctly when applied to a sample with known truth.',
     'This checks the selected projection in one known-target case.',
     'What does this particular pseudodata comparison establish?', 'Results', 'Avoid an unqualified claim of general correctness from one case.'),
    (74, 'This methodology is based upon ATLAS\'s prior multidimensional measurements and the body of knowledge regarding charged-jet observables.',
     'The parent ATLAS measurement already includes derived observables and validation in two-dimensional kinematic subregions (ATLAS Collaboration, 2024c). This study adds a documented four-cell projection and its conditional sensitivity analysis within that broader framework.',
     'What is the bounded contribution relative to ATLAS?', 'Discussion', 'Explicitly credit existing multivariate work and prevent an inflated novelty claim.'),
    (76, 'The percentage of real-data and nominal-generator fractions describe what parts of the selected shapes are different.',
     'The real-data and nominal-generator fractions show which parts of the selected shapes differ.',
     'What can be concluded from the nominal-generator comparison?', 'Discussion', 'Clarify the descriptive interpretation.'),
    (84, 'This pattern shows how well an unfolded weighted sample matches its target, which adds to the real-data comparison as it has a different statistical relationship to the unfolded weights.',
     'This pattern describes the residual difference from a known target in one example. It complements the real-data comparison because the independent truth sample has a different statistical relationship to the unfolded weights.',
     'How should the pseudodata residuals be interpreted?', 'Discussion', 'Keep the descriptive single-case interpretation explicit.'),
    (88, 'A single pseudo-data comparison does not supply any repeat unfolding coverage estimate.',
     'A single pseudodata comparison does not provide a repeated-unfolding coverage estimate.',
     'What important validation remains unavailable?', 'Limitations', 'Use the same coverage terminology as the methods.'),
    (91, 'Cells are shifted to provide explanation of the opposing marginal direction.',
     'The cell contrasts explain the opposing directions of the two marginal changes.',
     'What is the main descriptive finding?', 'Conclusion', 'Avoid suggesting that cells were altered to manufacture an explanation.'),
    (91, 'The binary indicator covariance is altered (-0.000169) to provide an alternative coordinate system for viewing the same joint distribution.',
     'The binary-indicator covariance changes by -0.000169, providing another association coordinate for the same joint distribution.',
     'What does the second association coordinate add?', 'Conclusion', 'Describe the observed change without a causal or inferential overclaim.'),
    (92, 'The estimated precision will vary depending upon what DD/Sherpa correlation structure is used.',
     'The conditional standard error varies with the DD/Sherpa correlation structure.',
     'How robust is the reported precision?', 'Conclusion', 'Connect the conclusion to the actual sensitivity calculation.'),
    (96, 'Acknowledgments and declarations', 'Acknowledgments',
     'Whose public data support the study?', 'Acknowledgments', 'Move unresolved personal declarations to the separate author checklist.'),
    (97, "The independent research is using ATLAS products that have been made available by the ATLAS collaboration. As such, it recognizes the ATLAS collaboration as the primary provider of the data. All aspects of the research including the author's affiliation, contribution, acknowledgements, funding, conflict of interest statements, permission to use copyrighted material, data/code attribution and use of artificial intelligence will be completed with the student's advisor per the submission guidelines.",
     'This independent study uses the public ATLAS measurement and event-weight release. The ATLAS Collaboration carried out the original data collection and unfolding. The secondary four-cell analysis presented here uses those released products.',
     'What work belongs to ATLAS and what work belongs to this study?', 'Acknowledgments', 'Retain supported attribution and avoid embedding invented or unfinished personal declarations in the paper.'),
]

THRESHOLD_TEXT = (
    'Both thresholds were computed as weighted-median cutoffs from the selected nominal-generator events, '
    'then frozen for all comparisons. Multiplicity is an integer, and the low category includes every event '
    'at the threshold of 11. Its reference fraction therefore need not equal one half. The four joint cells '
    'are also not constrained to contain equal fractions. These cutoffs give a compact comparison rule; '
    'they are not claimed to be unique or optimal. The threshold routines are recorded in src/shape.py and '
    'src/phase7_covariance.py.'
)


def canon(x):
    return etree.tostring(x, method='c14n')


def structural_verify(output):
    with ZipFile(PARENT) as a, ZipFile(output) as b:
        ar = etree.fromstring(a.read('word/document.xml'))
        br = etree.fromstring(b.read('word/document.xml'))
        tables_a = [canon(x) for x in ar.findall('w:body/w:tbl', NS)]
        tables_b = [canon(x) for x in br.findall('w:body/w:tbl', NS)]
        assert tables_a == tables_b and len(tables_a) == 3
        math_a = [canon(x) for x in ar.findall('.//m:oMath', NS)]
        math_b = [canon(x) for x in br.findall('.//m:oMath', NS)]
        assert math_a == math_b and len(math_a) == 1
        media = [x for x in a.namelist() if x.startswith('word/media/')]
        assert len(media) == 4
        assert all(a.read(x) == b.read(x) for x in media)
        refs_a = [canon(x) for x in ar.findall('w:body/w:p', NS)[-14:]]
        refs_b = [canon(x) for x in br.findall('w:body/w:p', NS)[-14:]]
        assert refs_a == refs_b
        assert not br.findall('.//w:ins', NS) and not br.findall('.//w:del', NS)
    manifest = json.loads((ROOT/'results/four-cell-v1/manifest.json').read_text())
    for rel, expected in manifest['files'].items():
        assert sha(ROOT/'results/four-cell-v1'/rel) == expected
    assert sha(ORIGINAL) == ORIGINAL_SHA
    assert sha(PARENT) == EXPECTED
    return {
        'parent_sha256': EXPECTED, 'output_sha256': sha(output),
        'output_bytes': output.stat().st_size,
        'original_sha256_verified': ORIGINAL_SHA,
        'tables_unchanged_xml': 3, 'figures_unchanged_bytes': 4,
        'native_equations_unchanged_xml': 1, 'references_unchanged_xml': 14,
        'frozen_release_payloads_verified': len(manifest['files']),
        'source_code_or_analysis_inputs_modified': False,
        'visual_qa': 'SEPARATE_RENDER_AND_INSPECTION_REQUIRED',
        'author_adviser_acceptance': 'PENDING_ACTUAL_REVIEW',
        'official_submission': 'NOT_PERFORMED'
    }


def xml_text(element, doc):
    parts = []
    for child in element:
        if child.tag == qn('w:r'):
            val = ''.join((node.text or '') if node.tag == qn('w:t') else '\n'
                          for node in child if node.tag in (qn('w:t'), qn('w:br')))
            vert = child.find('w:rPr/w:vertAlign', NS)
            if vert is not None and val:
                kind = vert.get(qn('w:val'))
                if kind == 'subscript': val = f'<sub>{val}</sub>'
                if kind == 'superscript': val = f'<sup>{val}</sup>'
            parts.append(val)
        elif child.tag == qn('w:hyperlink'):
            label = ''.join(child.xpath('.//w:t/text()'))
            rel = child.get(qn('r:id'))
            url = doc.part.rels[rel].target_ref if rel else ''
            parts.append(f'[{label}]({url})' if url else label)
        elif child.tag in (qn('m:oMath'), qn('m:oMathPara')):
            parts.append('$$\nL(p) = \\ln\\!\\left(\\frac{p_{LL}p_{HH}}{p_{LH}p_{HL}}\\right).\n$$')
    return ''.join(parts)


def write_markdown(doc, output_dir):
    chunks = []
    for block in doc.element.body:
        if block.tag == qn('w:p'):
            style = block.find('w:pPr/w:pStyle', NS)
            name = style.get(qn('w:val')) if style is not None else ''
            value = xml_text(block, doc)
            if value.endswith('$$.'):
                value = value[:-1]
            for blip in block.xpath('.//a:blip'):
                rel = blip.get(qn('r:embed'))
                part = doc.part.related_parts[rel]
                fname = Path(str(part.partname)).name
                images = output_dir/'figures'
                images.mkdir(exist_ok=True)
                (images/fname).write_bytes(part.blob)
                chunks.append(f'![Scientific figure](figures/{fname})')
            if value.strip():
                prefix = {'Title':'# ', 'Heading1':'## ', 'Heading2':'### '}.get(name,'')
                chunks.append(prefix + value)
        elif block.tag == qn('w:tbl'):
            rows = []
            for row in block.findall('w:tr',NS):
                cells = []
                for cell in row.findall('w:tc',NS):
                    val = ' '.join(xml_text(p,doc) for p in cell.findall('w:p',NS))
                    cells.append(val.replace('|','\\|'))
                rows.append(cells)
            chunks.append('\n'.join(['| '+' | '.join(rows[0])+' |', '| '+' | '.join(['---']*len(rows[0]))+' |']+
                                    ['| '+' | '.join(r)+' |' for r in rows[1:]]))
    path = output_dir/'ATLAS_Four_Cell_KTI_Assessment_Draft_2026-12-02.md'
    path.write_text('\n\n'.join(chunks)+'\n')
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=DEST)
    parser.add_argument('--audit-dir', type=Path, default=AUDIT)
    args = parser.parse_args()
    output_dir = args.output_dir.resolve()
    audit_dir = args.audit_dir.resolve()
    output = output_dir/'ATLAS_Four_Cell_KTI_Assessment_Draft_2026-12-02.docx'
    if output.exists():
        raise FileExistsError('Choose a fresh output directory; preserve previously reviewed copies.')
    assert sha(PARENT) == EXPECTED and sha(ORIGINAL) == ORIGINAL_SHA
    doc = Document(PARENT)
    ps = list(doc.paragraphs)
    assert len(ps) == 113
    ledger = []
    for idx, old, new, question, section, reason in EDITS:
        before = ps[idx].text
        replace_exact(ps[idx]._p, old, new)
        ledger.append({'parent_paragraph': idx, 'section':section, 'question':question,
                       'operation':'replace_exact_span','old':old,'new':new,'reason':reason,
                       'before_paragraph':before,'after_paragraph':ps[idx].text})
    byline = doc.add_paragraph()
    byline.paragraph_format.space_after = Pt(10)
    byline.paragraph_format.keep_with_next = True
    run = byline.add_run('Muhammad Wahid Hisyam\nClass X-6')
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0,0,0)
    ps[0]._p.addnext(byline._p)
    ledger.append({'parent_paragraph':0,'section':'Title','question':'Who is the student author?',
                   'operation':'insert_byline','new':byline.text,
                   'reason':'Use only the author name and class explicitly supplied by the user.'})
    threshold = doc.add_paragraph(THRESHOLD_TEXT)
    ps[18]._p.addnext(threshold._p)
    ledger.append({'parent_paragraph':18,'section':'Methods','question':'How were cutoffs chosen and why are cells unequal?',
                   'operation':'insert_threshold_explanation','new':THRESHOLD_TEXT,
                   'reason':'Make the existing generator-only weighted-median implementation and integer tie handling explicit.',
                   'evidence':['src/shape.py:weighted_median','src/shape.py:multiplicity_threshold','src/phase7_covariance.py:thresholds']})
    doc.core_properties.author = 'Muhammad Wahid Hisyam'
    doc.core_properties.subject = 'Complete descriptive KTI assessment draft for author review'
    doc.core_properties.comments = 'Parent SHA-256 '+EXPECTED+'; original SHA-256 '+ORIGINAL_SHA
    doc.core_properties.modified = datetime(2026,12,2,tzinfo=timezone.utc)
    output_dir.mkdir(parents=True,exist_ok=True)
    audit_dir.mkdir(parents=True,exist_ok=True)
    doc.save(output)
    stable_zip(output)
    result = structural_verify(output)
    md = write_markdown(doc,output_dir)
    result['markdown_sha256'] = sha(md)
    result['edit_operations'] = len(ledger)
    (audit_dir/'MANUSCRIPT_EDIT_LEDGER.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
    (audit_dir/'MANUSCRIPT_STRUCTURAL_VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
