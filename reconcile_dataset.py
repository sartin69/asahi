from __future__ import annotations

import csv
import hashlib
import html
import json
import re
import zipfile
from datetime import datetime
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as ET

BASE = Path(r"C:\Users\sarth\Desktop\Article combo final\New folder")
OUT = Path(r"C:\Users\sarth\Desktop\Asahi\dataset_reconciliation")
SOURCES = [("html_172", BASE / "articles"), ("html_archive_970", BASE / "shamshad sir project")]
DOCX = BASE / "Strict_Verified_Combined_LR1.docx"
DOCX_SOURCES = [
    ("word_128_strict", DOCX),
]
KEYWORDS = re.compile(r"war|conflict|battle|bomb|nuclear|hiroshima|nagasaki|gaza|ukraine|palestin|israel|memory|atrocit|histor|suffer|civilian|famine|starv|witness|peace|military|occupation|genocide|hiroshima|nanjing|holocaust", re.I)
DATE_RE = re.compile(r"\b(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\.?\s+\d{1,2},?\s+20\d{2}\b", re.I)


class ArticleHTML(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = False
        self.title_parts = []
        self.meta = {}
        self.p = False
        self.p_parts = []
        self.paragraphs = []
        self.article_text_depth = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "meta":
            k = a.get("property") or a.get("name")
            if k:
                self.meta[k.lower()] = a.get("content", "")
        elif tag == "title":
            self.title = True
        elif tag == "div" and "articletext" in a.get("class", "").lower():
            self.article_text_depth = 1
        elif tag == "div" and self.article_text_depth:
            self.article_text_depth += 1
        elif tag == "p" and self.article_text_depth:
            self.p = True
            self.p_parts = []

    def handle_endtag(self, tag):
        if tag == "title": self.title = False
        if tag == "p" and self.p:
            t = clean(" ".join(self.p_parts))
            if t: self.paragraphs.append(t)
            self.p = False
        if tag == "div" and self.article_text_depth:
            self.article_text_depth -= 1

    def handle_data(self, data):
        if self.title: self.title_parts.append(data)
        if self.p: self.p_parts.append(data)


def clean(s: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(s or "")).strip()


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def hash_text(s: str) -> str:
    return hashlib.sha256(norm(s).encode("utf-8")).hexdigest()


def normalize_date(s: str) -> str:
    s = clean(s)
    if not s: return ""
    for fmt in ("%Y-%m-%d", "%Y-%m-%dT%H:%M:%S%z", "%B %d, %Y", "%b %d, %Y", "%b. %d, %Y"):
        try: return datetime.strptime(s[:25], fmt).date().isoformat()
        except ValueError: pass
    return s


def html_record(path: Path, source: str) -> dict:
    raw = path.read_text(encoding="utf-8", errors="replace")
    p = ArticleHTML()
    p.feed(raw)
    title = clean(" ".join(p.title_parts))
    title = re.sub(r"^VOX\s+POPULI\s*:\s*", "", title, flags=re.I)
    title = re.sub(r"\s*\|\s*The Asahi Shimbun.*$", "", title, flags=re.I)
    canonical = p.meta.get("og:url", "") or p.meta.get("twitter:url", "")
    canonical = canonical.split("?")[0].split("#")[0].rstrip("/") if canonical else ""
    canonical = re.sub(r"^http://", "https://", canonical, flags=re.I)
    text = "\n\n".join(p.paragraphs)
    raw_dates = re.findall(r"\b20\d{2}-\d{2}-\d{2}(?:T[^\"' ]+)?", raw)
    dates = DATE_RE.findall(" ".join([title, *p.paragraphs[:2], p.meta.get("article:published_time", "")]))
    date = p.meta.get("article:published_time", "") or (raw_dates[0] if raw_dates else (dates[0] if dates else ""))
    date = normalize_date(date)
    return record(path, source, title, date, canonical, text, len(p.paragraphs), len(raw), "html")


def record(path, source, title, date, url, body, paragraphs, bytes_n, kind):
    body = "\n\n".join(clean(part) for part in body.splitlines() if clean(part))
    title = clean(title)
    key = url.lower() if url else "titlebody:" + hash_text(title + " " + body[:1500])
    return {
        "record_id": hashlib.sha256((source + str(path)).encode()).hexdigest()[:16],
        "source": source, "source_path": str(path), "source_type": kind,
        "title": title, "publication_date": date, "canonical_url": url,
        "article_key": key, "body": body, "body_chars": len(body),
        "word_count": len(body.split()), "paragraph_count": paragraphs,
        "source_bytes": bytes_n,
        "body_sha256": hashlib.sha256(norm(body).encode()).hexdigest() if body else "",
        "keyword_screen": bool(KEYWORDS.search(title + " " + body)),
        "relevance_status": "candidate_for_human_review" if KEYWORDS.search(title + " " + body) else "not_yet_screened",
        "quality_flags": []
    }


def docx_records(path: Path, source: str):
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    text = "\n".join("".join(t.itertext()) for t in root.findall(".//w:p", ns))
    out = []
    starts = list(re.finditer(r"BEGINNING OF ARTICLE (\d+)", text))
    for i, start in enumerate(starts):
        chunk = text[start.start():starts[i + 1].start() if i + 1 < len(starts) else len(text)]
        link = re.search(r"ARTICLE LINK:\s*(https?://\S+)", chunk)
        title_match = re.search(r"TITLE:\s*(.*?)BODY:", chunk, re.S)
        body_match = re.search(r"BODY:(.*?)(?:END OF ARTICLE \d+|$)", chunk, re.S)
        if not (link and title_match and body_match):
            continue
        url, title, body = link.group(1), title_match.group(1), body_match.group(1)
        # Strip the publisher footer while preserving article paragraphs.
        body = re.split(r"\*\s*\*\s*\*\s*Vox Populi", body, maxsplit=1, flags=re.I)[0]
        date_matches = DATE_RE.findall(body[-400:])
        url = re.sub(r"^http://", "https://", url.rstrip(".,"), flags=re.I)
        out.append(record(path, source, title, normalize_date(date_matches[-1]) if date_matches else "", url, body, 0, path.stat().st_size, "docx_embedded"))
    return out


def write_csv(path, rows, fields):
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader(); w.writerows(rows)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    source_counts = {}
    for source, folder in SOURCES:
        files = sorted(folder.glob("*.html"))
        source_counts[source] = len(files)
        for i, path in enumerate(files, 1):
            try:
                r = html_record(path, source)
                if not r["canonical_url"]: r["quality_flags"].append("missing_canonical_url")
                if not r["title"]: r["quality_flags"].append("missing_title")
                if r["body_chars"] < 500: r["quality_flags"].append("short_or_empty_body")
                if not r["publication_date"]: r["quality_flags"].append("missing_publication_date")
                rows.append(r)
            except Exception as e:
                rows.append(record(path, source, "", "", "", "", 0, path.stat().st_size, "html"))
                rows[-1]["quality_flags"].append("parse_error:" + type(e).__name__)
            if i % 100 == 0: print(f"parsed {source}: {i}/{len(files)}", flush=True)
    for source, path in DOCX_SOURCES:
        rows.extend(docx_records(path, source))

    groups = defaultdict(list)
    for r in rows: groups[r["article_key"]].append(r)
    # Canonical master retains one preferred copy but records every contributing provenance path.
    master = []
    dups = []
    for key, g in sorted(groups.items()):
        g.sort(key=lambda x: (x["body_chars"] == 0, x["source"] != "html_172", -x["body_chars"]))
        winner = dict(g[0])
        winner["provenance_sources"] = sorted({x["source"] for x in g})
        winner["provenance_paths"] = sorted({x["source_path"] for x in g})
        winner["source_record_count"] = len(g)
        # Human eligibility is deliberately unset; keyword screening is not a relevance decision.
        winner["relevance_status"] = "candidate_for_human_review" if any(x["keyword_screen"] for x in g) else "not_yet_screened"
        master.append(winner)
        if len(g) > 1:
            dups.append({"article_key": key, "canonical_url": winner["canonical_url"], "title": winner["title"], "record_count": len(g), "sources": " | ".join(winner["provenance_sources"]), "paths": " | ".join(winner["provenance_paths"]), "body_variants": len({x["body_sha256"] for x in g if x["body_sha256"]})})

    bad = [r for r in rows if r["quality_flags"]]
    source_overlap = []
    for key, g in sorted(groups.items()):
        source_overlap.append({"article_key": key, "canonical_url": g[0]["canonical_url"], "title": g[0]["title"], "sources": " | ".join(sorted({x["source"] for x in g})), "source_count": len({x["source"] for x in g}), "records": len(g)})
    fields = list(rows[0].keys())
    write_csv(OUT / "source_records.csv", rows, fields)
    write_csv(OUT / "canonical_article_inventory.csv", master, fields + ["provenance_sources", "provenance_paths", "source_record_count"])
    write_csv(OUT / "duplicate_report.csv", dups, ["article_key","canonical_url","title","record_count","sources","paths","body_variants"])
    write_csv(OUT / "incomplete_record_report.csv", bad, fields)
    write_csv(OUT / "source_overlap_report.csv", source_overlap, ["article_key","canonical_url","title","sources","source_count","records"])
    # Keep original prose in a UTF-8 JSONL master; no record is silently excluded.
    with (OUT / "cleaned_master_dataset.jsonl").open("w", encoding="utf-8") as f:
        for r in master: f.write(json.dumps(r, ensure_ascii=False) + "\n")
    dates = sorted(r["publication_date"] for r in master if re.fullmatch(r"20\d{2}-\d{2}-\d{2}", r["publication_date"]))
    stats = {
        "source_file_counts": source_counts,
        "source_records_including_docx": len(rows),
        "canonical_records": len(master),
        "records_with_canonical_url": sum(bool(r["canonical_url"]) for r in master),
        "duplicate_groups": len(dups),
        "duplicate_source_records_beyond_canonical": sum(x["record_count"]-1 for x in dups),
        "records_with_quality_flags": len(bad),
        "records_keyword_screened_for_human_review": sum(r["keyword_screen"] for r in master),
        "eligible_articles": None,
        "eligibility_note": "No article is declared eligible by keyword screening; human relevance review is required.",
        "article_length_words": {"mean": round(sum(r["word_count"] for r in master)/max(len(master),1),1), "median": sorted(r["word_count"] for r in master)[len(master)//2] if master else 0},
        "paragraph_sentence_counts": "Paragraph counts are recorded when extracted from HTML. Sentence counts are not finalized until parser/segmentation QA.",
        "date_range_iso": [dates[0], dates[-1]] if dates else [],
        "role_feature_relationship_distributions": "Not available before human annotation; intentionally not fabricated.",
    }
    (OUT / "corpus_statistics.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(stats, ensure_ascii=False, indent=2))


if __name__ == "__main__": main()
