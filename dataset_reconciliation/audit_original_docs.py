from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import csv, re, hashlib

ROOT = Path(r"C:\Users\sarth\Desktop\Article combo final")
OUT = Path(r"C:\Users\sarth\Desktop\Asahi\dataset_reconciliation")
DOCS = [
    ("analysis_60_initial", ROOT / "combined articles 1st .docx"),
    ("analysis_60_numbered", ROOT / "Combined_LR1_Numbered_Articles.docx"),
    ("analysis_60_updated", ROOT / "Updated_Combined_LR1_Articles.docx"),
    ("archive_128_numbered", ROOT / "Numbered_Combined_Articles.docx"),
    ("archive_128_updated", ROOT / "Updated_Numbered_Combined_Articles.docx"),
    ("archive_128_strict", ROOT / "New folder" / "Strict_Verified_Combined_LR1.docx"),
]
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}

def extract(path, source):
    with ZipFile(path) as z: root = ET.fromstring(z.read("word/document.xml"))
    text = "\n".join("".join(p.itertext()) for p in root.findall(".//w:p", NS))
    starts = list(re.finditer(r"BEGINNING OF ARTICLE (\d+)", text))
    out=[]
    for i,m in enumerate(starts):
        block=text[m.start():starts[i+1].start() if i+1<len(starts) else len(text)]
        url=re.search(r"ARTICLE LINK:\s*(https?://\S+)",block)
        title=re.search(r"TITLE:\s*(.*?)BODY:",block,re.S)
        body=re.search(r"BODY:(.*?)(?:END OF ARTICLE \d+|$)",block,re.S)
        if not (url and title and body): continue
        u=re.sub(r"^http://","https://",url.group(1).rstrip(".,"),flags=re.I)
        b=body.group(1).strip()
        out.append({"source_document":source,"source_path":str(path),"article_number":m.group(1),"canonical_url":u,"article_id":re.search(r"/articles/(\d+)",u).group(1),"title":title.group(1).strip(),"body_chars":len(b),"body_sha256":hashlib.sha256(re.sub(r"\s+"," ",b).encode()).hexdigest()})
    return out

records=[]
for source,path in DOCS: records.extend(extract(path,source))
with (OUT/"document_source_map.csv").open("w",newline="",encoding="utf-8-sig") as f:
    w=csv.DictWriter(f,fieldnames=records[0].keys());w.writeheader();w.writerows(records)
analysis=[r for r in records if r["source_document"].startswith("analysis_60")]
unique={r["article_id"]:r for r in analysis}
assert len(unique)==60, f"Expected current 60-link compilation, got {len(unique)}"
with (OUT/"claimed_59_subset_candidates.csv").open("w",newline="",encoding="utf-8-sig") as f:
    fields=["article_id","canonical_url","title","body_chars","source_versions","subset_status"]
    w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
    for r in unique.values():
        versions=sorted({x["source_document"] for x in analysis if x["article_id"]==r["article_id"]})
        w.writerow({"article_id":r["article_id"],"canonical_url":r["canonical_url"],"title":r["title"],"body_chars":r["body_chars"],"source_versions":" | ".join(versions),"subset_status":"candidate list has 60 unique links; exact 59 not established"})
print(f"records={len(records)} analysis_60_versions={len(analysis)} analysis_60_unique={len(unique)}")
