"""Create a simple filterable XLSX from the current draft CSV exports.

Fallback used because the bundled artifact-tool import failed in this session.
All source values are kept as text; this workbook contains no calculations.
"""
import csv
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "WarNarrative_Annotated_Draft_413.xlsx"
SHEETS = [
    ("Article Labels", "article_labels_draft.csv", [18, 45, 15, 48, 25, 24, 22, 70]),
    ("Paragraph Labels", "paragraph_labels_draft.csv", [18, 45, 15, 48, 17, 18, 30, 25, 25, 55, 22, 20, 20, 20, 20, 20, 20, 20, 65, 75]),
    ("Relationship Edges", "relationship_edges_draft.csv", [18, 25, 25, 38, 30, 80, 80, 80, 22, 18, 22, 60]),
    ("Coverage", "annotation_coverage.csv", [18, 45, 15, 24, 24, 24, 35, 70]),
]

def col(n):
    out = ""
    while n:
        n, rem = divmod(n - 1, 26)
        out = chr(65 + rem) + out
    return out

def xml_cell(ref, value, style=None):
    if value is None:
        value = ""
    value = str(value)
    s = f' s="{style}"' if style is not None else ""
    return f'<c r="{ref}" t="inlineStr"{s}><is><t xml:space="preserve">{escape(value)}</t></is></c>'

workbook_sheets = []
sheet_rels = []
content_overrides = []
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for index, (sheet_name, csv_name, widths) in enumerate(SHEETS, 1):
        with (ROOT / csv_name).open("r", encoding="utf-8-sig", newline="") as f:
            rows = list(csv.reader(f))
        if not rows:
            rows = [[]]
        ncols = max(len(r) for r in rows)
        coldefs = "".join(f'<col min="{i}" max="{i}" width="{widths[i-1] if i <= len(widths) else 24}" customWidth="1"/>' for i in range(1, ncols + 1))
        row_xml = []
        for rix, row in enumerate(rows, 1):
            cells = []
            for cix, value in enumerate(row, 1):
                cells.append(xml_cell(f"{col(cix)}{rix}", value, 1 if rix == 1 else None))
            row_xml.append(f'<row r="{rix}">{"".join(cells)}</row>')
        last = f"{col(ncols)}{len(rows)}"
        firstrow = f"A1:{col(ncols)}1"
        sheet_xml = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
<sheetViews><sheetView workbookViewId="0" showGridLines="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/><selection pane="bottomLeft" activeCell="A2" sqref="A2"/></sheetView></sheetViews>
<cols>{coldefs}</cols><sheetData>{"".join(row_xml)}</sheetData>
<autoFilter ref="A1:{last}"/><tableParts count="0"/>
</worksheet>'''
        z.writestr(f"xl/worksheets/sheet{index}.xml", sheet_xml)
        workbook_sheets.append(f'<sheet name="{escape(sheet_name)}" sheetId="{index}" r:id="rId{index}"/>')
        sheet_rels.append(f'<Relationship Id="rId{index}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{index}.xml"/>')
        content_overrides.append(f'<Override PartName="/xl/worksheets/sheet{index}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>')
    styles_id = len(SHEETS) + 1
    z.writestr("xl/styles.xml", '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
<fonts count="2"><font><sz val="10"/><name val="Aptos"/></font><font><b/><color rgb="FFFFFFFF"/><sz val="10"/><name val="Aptos"/></font></fonts>
<fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FF17365D"/><bgColor indexed="64"/></patternFill></fill></fills>
<borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>
<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>
<cellXfs count="2"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf><xf numFmtId="0" fontId="1" fillId="2" borderId="0" xfId="0" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf></cellXfs>
<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>
</styleSheet>''')
    z.writestr("xl/_rels/workbook.xml.rels", f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{"".join(sheet_rels)}<Relationship Id="rId{styles_id}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>''')
    z.writestr("xl/workbook.xml", f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>{"".join(workbook_sheets)}</sheets></workbook>''')
    z.writestr("_rels/.rels", '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>''')
    z.writestr("[Content_Types].xml", f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>{"".join(content_overrides)}</Types>''')
print(OUT)
