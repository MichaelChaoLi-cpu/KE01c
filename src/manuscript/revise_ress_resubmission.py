"""Apply the RESS prose revision while preserving existing EndNote fields.

New citations are ordinary author-year text for the author's manual EndNote
insertion. The manuscript is not citation-final until that insertion is done.
No calculations, table cells, figures, or native equations are changed.
"""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import html
import json
import re
import shutil

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph
from lxml import etree

ROOT = Path(__file__).resolve().parents[2]
TARGET = ROOT / "article/deliverables/Reliability Engineering & System Safety/KE01c.docx"
WORK = ROOT / "article/revisions/ress-20261009"
BACKUP = WORK / "KE01c.pre-revision.docx"
LIBRARY = Path("/Users/lichao/Development/UnaReferenceLibrary/references/ris")
SPEC = WORK / "revision-spec.json"
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
      "m": "http://schemas.openxmlformats.org/officeDocument/2006/math"}

# Labels are the visible original EndNote cache, including its malformed names.
# They are resolved against the corresponding original bibliography paragraph.
LABELS = {
    "Achour & Miyajima, 2020": 147,
    "Ana Maria Mager et al., 2025": 148,
    "Blagojević et al., 2022": 149,
    "Chandra & Olivia, 2014": 150,
    "Chu et al., 2023": 151,
    "Coar et al., 2019": 152,
    "Cousins et al., 2012": 153,
    "Davis, 2014": 154,
    "Del Pinto et al., 2024": 155,
    "Fire & Disaster Management Agency Disaster Response, 2026": 156,
    "Fukuoka District Meteorological, 2026": 157,
    "Gehl et al., 2020": 158,
    "Hannah et al., 2024": 159,
    "Himoto et al., 2013": 160,
    "Jungyul, 2005": 161,
    "Kc et al., 2020": 162,
    "Kiranjot et al., 2026": 163,
    "Kumamoto Prefectural, 2026": 164,
    "Lam et al., 2021": 165,
    "Lee et al., 2008": 166,
    "Li & Managi, 2025": 167,
    "Liu et al., 2025": 168,
    "Loos et al., 2020": 169,
    "Luo et al., 2022": 170,
    "Maohui et al., 2024": 171,
    "Michael & Susilawati, 2012": 172,
    "Monfort et al., 2019": 173,
    "Moya et al., 2020": 174,
    "Nishino, 2025": 175,
    "Nitheesh & Bhavathrathan, 2025": 176,
    "Shunshun et al., 2023": 177,
    "Utkarsh et al., 2022": 178,
    "Wilson et al., 2021": 179,
    "Zhang et al., 2024": 180,
}


def digest(value):
    return sha256(value).hexdigest()


def normalize_doi(text):
    found = re.search(r"10\.\d{4,9}/[^\s]+", text or "", re.I)
    return found.group().rstrip(" .;").lower() if found else None


def parse_ris_record(text):
    fields = {}
    key = None
    for line in text.splitlines():
        match = re.match(r"^([A-Z0-9]{2})  - ?(.*)$", line)
        if match:
            key = match[1]
            fields.setdefault(key, []).append(html.unescape(match[2]).strip())
        elif key and line.strip():
            fields[key][-1] += " " + line.strip()
    return fields


def ris_index():
    index = {}
    for path in sorted(LIBRARY.glob("*.ris")):
        if path.name.startswith("._"):
            continue
        text = path.read_text(encoding="utf-8-sig", errors="replace")
        for part in re.split(r"(?=^TY  - )", text, flags=re.M):
            f = parse_ris_record(part)
            doi = normalize_doi(" ".join(f.get("DO", [])))
            if doi:
                index.setdefault(doi, []).append((path, f))
    return index


def authors_from_ris(f):
    names = f.get("AU", f.get("A1", []))
    result = []
    for name in names:
        if "," in name:
            family, given = name.split(",", 1)
            initials = "".join(x[0].upper() for x in re.findall(r"[^\W\d_]+", given))
            result.append(family.strip() + (" " + initials if initials else ""))
        else:
            result.append(name)
    return ", ".join(result)


def format_ris(f, doi):
    first = lambda *keys: next((f[k][0] for k in keys if f.get(k)), "")
    title = first("TI", "T1").rstrip(".")
    venue = first("JO", "JF", "T2", "JA")
    year = first("PY", "Y1", "DA")[:4]
    volume = first("VL")
    pages = first("SP")
    end = first("EP")
    if end and end != pages:
        pages += "–" + end
    details = year + (";" + volume if volume else "") + (":" + pages if pages else "")
    return f"{authors_from_ris(f)}. {title}. {venue} {details}. https://doi.org/{doi}."


def format_new_metadata(m):
    authors = []
    for a in m.get("author", []):
        initials = "".join(x[0].upper() for x in re.findall(r"[^\W\d_]+", a.get("given", "")))
        authors.append(a["family"] + (" " + initials if initials else ""))
    year = m["published"]["date-parts"][0][0]
    volume = m.get("volume", "")
    pages = m.get("page", m.get("article-number", ""))
    details = str(year) + (";" + volume if volume else "") + (":" + pages if pages else "")
    title = html.unescape(m["title"][0]).rstrip(".")
    venue = html.unescape(m["container-title"][0])
    return f"{', '.join(authors)}. {title}. {venue} {details}. https://doi.org/{m['DOI']}."


def set_text(p, text):
    assert not p._p.xpath(".//m:oMath|.//w:drawing"), "Do not replace math or figures"
    first_run = next((r for r in p.runs if r.text), None)
    rpr = deepcopy(first_run._r.rPr) if first_run is not None and first_run._r.rPr is not None else None
    # Retain any existing complete field whose cached display occurs verbatim
    # in the replacement. This preserves both EN.CITE and nested EN.CITE.DATA.
    field_blocks = []
    depth, block = 0, []
    for child in list(p._p):
        fields = list(child.iter(qn("w:fldChar")))
        begins = sum(f.get(qn("w:fldCharType")) == "begin" for f in fields)
        ends = sum(f.get(qn("w:fldCharType")) == "end" for f in fields)
        if depth or begins:
            block.append(deepcopy(child))
            depth += begins - ends
            if depth == 0:
                display = "".join(t.text or "" for c in block for t in c.iter(qn("w:t")))
                if display and display in text:
                    field_blocks.append((display, block))
                block = []
    assert depth == 0
    for child in list(p._p):
        if child.tag != qn("w:pPr"):
            p._p.remove(child)
    while text:
        matches = [(text.find(display), display, nodes) for display, nodes in field_blocks if display in text]
        if not matches:
            run = p.add_run(text)
            if rpr is not None:
                run._r.insert(0, deepcopy(rpr))
            break
        at, display, nodes = min(matches, key=lambda value: value[0])
        if at:
            run = p.add_run(text[:at])
            if rpr is not None:
                run._r.insert(0, deepcopy(rpr))
        for node in nodes:
            p._p.append(deepcopy(node))
        text = text[at + len(display):]


def insert_after(anchor, text, style, normal_template):
    node = OxmlElement("w:p")
    if normal_template._p.pPr is not None and style == "Normal":
        node.append(deepcopy(normal_template._p.pPr))
    anchor._p.addnext(node)
    p = Paragraph(node, anchor._parent)
    p.style = style
    p.add_run(text)
    return p


def replace_span(p, start, end, replacement):
    """Replace visible Word text only; native OMML expressions remain untouched."""
    texts = p._p.xpath(".//w:t")
    offset = 0
    started = False
    for t in texts:
        text = t.text or ""
        a, b = offset, offset + len(text)
        offset = b
        if b <= start or a >= end:
            continue
        prefix = text[:max(0, start - a)]
        suffix = text[max(0, end - a):] if end < b else ""
        t.text = prefix + (replacement if not started else "") + suffix
        t.set(qn("xml:space"), "preserve")
        started = True
    assert started


def structural(doc):
    return {
        "table_xml": [digest(etree.tostring(t._tbl)) for t in doc.tables],
        "math_xml": [digest(etree.tostring(m)) for m in doc._element.xpath(".//m:oMath")],
        "drawing_xml": [digest(etree.tostring(m)) for m in doc._element.xpath(".//w:drawing")],
        "section_xml": [digest(etree.tostring(s._sectPr)) for s in doc.sections],
    }


def main():
    WORK.mkdir(parents=True, exist_ok=True)
    if not BACKUP.exists():
        shutil.copy2(TARGET, BACKUP)
    doc = Document(BACKUP)
    original = doc.paragraphs[:]
    invariant = structural(doc)
    assert original[146].text == "Reference:" and original[0].text.startswith("Post-Earthquake")
    spec = json.loads(SPEC.read_text())
    records = {}
    new_keys = []
    for path in sorted((WORK / "references").glob("10*.json")):
        m = json.loads(path.read_bytes())["message"]
        key = m["DOI"].lower()
        authors = m["author"]
        year = str(m["published"]["date-parts"][0][0])
        if len(authors) == 2:
            narrative = authors[0]["family"] + " and " + authors[1]["family"]
            parenthetical = authors[0]["family"] + " & " + authors[1]["family"]
        else:
            narrative = authors[0]["family"] + " et al."
            parenthetical = narrative
        records[key] = {"text": format_new_metadata(m), "doi": key, "source": str(path.relative_to(ROOT)),
                        "ris": str(path.with_suffix(".ris").relative_to(ROOT)), "narrative": narrative,
                        "parenthetical": parenthetical, "year": year}
        new_keys.append(key)
    assert len(new_keys) == 9

    original_fields = len(doc._element.xpath(".//w:instrText"))
    for number, text in spec["replace_paragraphs"].items():
        set_text(original[int(number)], text)
    for number, entries in spec["insert_after"].items():
        anchor = original[int(number)]
        for item in entries:
            anchor = insert_after(anchor, item["text"], item["style"], original[10])

    occurrences = []
    token_pattern = re.compile(r"\{cite:([^}]+)\}")
    section = ""
    paragraph_number = 0
    for p in doc.paragraphs:
        paragraph_number += 1
        if p.style.name.startswith("Heading"):
            section = p.text
        visible = "".join(t.text or "" for t in p._p.xpath(".//w:t"))
        spans = []
        paragraph_occurrences = []
        delta = 0
        for match in token_pattern.finditer(visible):
            key = match.group(1)
            r = records[key]
            narrative = visible[:match.start()].rstrip().casefold().endswith(r["narrative"].casefold())
            replacement = "(" + r["year"] + ")" if narrative else "(" + r["parenthetical"] + ", " + r["year"] + ")"
            spans.append((match.start(), match.end(), replacement))
            occurrence = {"location": len(occurrences) + 1, "section": section,
                                "paragraph_number": paragraph_number, "paragraph_opening": visible[:130],
                                "left_anchor": visible[max(0, match.start()-110):match.start()],
                                "right_anchor": visible[match.end():match.end()+140], "display_text": replacement,
                                "endnote_exclude_author": narrative, "doi": key, "ris": r["ris"],
                                "display_start": match.start() + delta}
            occurrences.append(occurrence)
            paragraph_occurrences.append(occurrence)
            delta += len(replacement) - len(match.group())
        for start, end, replacement in reversed(spans):
            replace_span(p, start, end, replacement)
        revised_visible = "".join(t.text or "" for t in p._p.xpath(".//w:t"))
        for o in paragraph_occurrences:
            start = o["display_start"]
            end = start + len(o["display_text"])
            assert revised_visible[start:end] == o["display_text"]
            o["paragraph_opening"] = revised_visible[:130]
            o["left_anchor"] = revised_visible[max(0, start-110):start]
            o["right_anchor"] = revised_visible[end:end+140]

    # Remove the obsolete SHAP reference; EndNote will regenerate the complete
    # bibliography when the author inserts the nine new records and updates it.
    original[167]._p.getparent().remove(original[167]._p)

    assert structural(doc) == invariant, "Figures, tables, equations or sections changed"
    assert set(new_keys) == {o["doi"] for o in occurrences}
    remaining_fields = len(doc._element.xpath(".//w:instrText"))
    assert remaining_fields >= original_fields - 3
    assert not doc._element.xpath(".//w:ins|.//w:del|.//w:commentRangeStart|.//w:commentReference")
    assert "{cite:" not in "\n".join(p.text for p in doc.paragraphs)
    doc.save(TARGET)
    saved = Document(TARGET)
    assert structural(saved) == invariant
    with ZipFile(BACKUP) as before, ZipFile(TARGET) as after:
        media_before = {n: digest(before.read(n)) for n in before.namelist() if n.startswith("word/media/")}
        media_after = {n: digest(after.read(n)) for n in after.namelist() if n.startswith("word/media/")}
        assert media_before == media_after
    checks = {"input_sha256": digest(BACKUP.read_bytes()), "output_sha256": digest(TARGET.read_bytes()),
              "output": str(TARGET.relative_to(ROOT)), "backup": str(BACKUP.relative_to(ROOT)),
              "tables_unchanged": len(doc.tables), "native_math_objects_unchanged": len(invariant["math_xml"]),
              "drawings_unchanged": len(invariant["drawing_xml"]), "media_files_unchanged": len(media_before),
              "sections_unchanged": len(doc.sections), "tracked_changes": 0, "comments": 0,
              "citation_mode": "existing EndNote fields preserved; nine new author-year records await manual insertion",
              "original_field_instructions": original_fields, "retained_field_instructions": remaining_fields,
              "citation_finalization_pending": True, "manual_insertion_locations": len(occurrences),
              "new_journal_references": len(new_keys), "new_ress_references": sum("j.ress." in k for k in new_keys),
              "references": list(records.values()), "insertion_locations": occurrences}
    (WORK / "revision-validation.json").write_text(json.dumps(checks, ensure_ascii=False, indent=2) + "\n")
    (WORK / "revised-text.txt").write_text("\n\n".join(p.text for p in saved.paragraphs if p.text) + "\n")
    guide = ["RESS manuscript EndNote insertion guide", "", "Import the nine downloaded RIS files in references/.",
             "Replace each ordinary-text citation below with an EndNote citation. For narrative citations, use Exclude Author.",
             "After all insertions, use Update Citations and Bibliography and select the target journal's output style.",
             "The current working DOCX is not citation-final. Its original EndNote fields are retained; no new records were fabricated.", ""]
    for o in occurrences:
        guide.extend([f"Location {o['location']} — {o['section']}",
                      "Paragraph begins: " + o["paragraph_opening"].split("{cite:")[0],
                      "Find text: " + o["left_anchor"] + o["display_text"] + o["right_anchor"],
                      "DOI: " + o["doi"], "RIS: " + o["ris"],
                      "EndNote Exclude Author: " + str(o["endnote_exclude_author"]), ""])
    (WORK / "endnote-insertion-guide.txt").write_text("\n".join(guide) + "\n")
    print(json.dumps({k: v for k, v in checks.items() if k not in ("references", "insertion_locations")}, indent=2))


if __name__ == "__main__":
    main()
