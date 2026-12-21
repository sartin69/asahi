"""Consolidate reviewed-workbook draft rows and incremental JSONL batches.

This only reorganizes assistant draft annotations; it does not create labels.
The source HTML-derived master and approved-corpus manifest are read-only.
"""
from __future__ import annotations

import csv
import json
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "full_corpus_annotation"
PILOT = ROOT / "outputs" / "annotation_pilot" / "annotation_pilot_workbook.xlsx"
APPROVED = ROOT / "dataset_reconciliation" / "approved_computational_corpus_413.jsonl"
MASTER = ROOT / "dataset_reconciliation" / "cleaned_master_dataset.jsonl"

NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}

THEMES = {
    "theme_war_armed_conflict": "War / armed conflict",
    "theme_civilian_suffering_casualties": "Civilian suffering or casualties",
    "theme_humanitarian_displacement_hunger_aid": "Humanitarian crisis / displacement / hunger / aid",
    "theme_natural_disaster_public_health": "Natural disaster or public-health catastrophe",
    "theme_historical_memory_atrocity_trauma": "Historical memory / atrocity / trauma",
    "theme_institutional_violence_responsibility": "Institutional violence / state or organizational responsibility",
    "theme_ethical_responsibility_justice": "Ethical responsibility / justice / obligation",
    "theme_other_suffering": "Other suffering (describe)",
}
FEATURES = {
    "feature_personal_anecdote": "Personal anecdote",
    "feature_historical_allusion": "Historical allusion",
    "feature_metaphor": "Metaphor",
    "feature_irony": "Irony",
    "feature_quotation": "Quotation",
    "feature_moral_questioning": "Moral questioning",
    "feature_historical_analogy": "Historical analogy",
    "feature_emotional_appeal": "Emotional appeal",
}


def read_jsonl(path: Path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def workbook_sheets(path: Path):
    """Read cell values from the supplied xlsx with the Python standard library."""
    with zipfile.ZipFile(path) as zf:
        wb = ET.fromstring(zf.read("xl/workbook.xml"))
        rels = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rel_map = {item.attrib["Id"]: item.attrib["Target"].lstrip("/") for item in rels}
        shared = []
        if "xl/sharedStrings.xml" in zf.namelist():
            ss = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in ss.findall("m:si", NS):
                shared.append("".join(t.text or "" for t in si.iter("{" + NS["m"] + "}t")))
        result = {}
        for sheet in wb.find("m:sheets", NS):
            name = sheet.attrib["name"]
            target = rel_map[sheet.attrib["{" + NS["r"] + "}id"]]
            target = target if target.startswith("xl/") else "xl/" + target
            root = ET.fromstring(zf.read(target))
            rows = root.findall(".//m:sheetData/m:row", NS)
            matrix = []
            for row in rows:
                values = []
                for cell in row.findall("m:c", NS):
                    value = cell.find("m:v", NS)
                    raw = value.text if value is not None else ""
                    if cell.attrib.get("t") == "s" and raw:
                        raw = shared[int(raw)]
                    elif cell.attrib.get("t") == "inlineStr":
                        raw = "".join(t.text or "" for t in cell.iter("{" + NS["m"] + "}t"))
                    values.append((cell.attrib["r"], raw))
                matrix.append(values)
            result[name] = matrix
        return result


def table_rows(matrix):
    if not matrix:
        return []
    headers = [value for _, value in matrix[0]]
    parsed = []
    for row in matrix[1:]:
        record = {}
        for cell_ref, value in row:
            col = re.match(r"[A-Z]+", cell_ref).group(0)
            n = 0
            for char in col:
                n = n * 26 + ord(char) - 64
            if n - 1 < len(headers):
                record[headers[n - 1]] = value
        if any(str(v).strip() for v in record.values()):
            parsed.append(record)
    return parsed


def yes(value):
    return str(value).strip().lower() in {"yes", "y", "true", "1"}


def split_ids(value):
    return [x.strip() for x in re.split(r"[,;\n]+", str(value or "")) if x.strip()]


def convert_pilot(sheets):
    arts = table_rows(sheets["Article Labels"])
    paras = table_rows(sheets["Paragraph Labels"])
    edges = table_rows(sheets["Relationship Edges"])
    converted = []
    for r in arts:
        if not r.get("Article ID"):
            continue
        converted.append({
            "record_type": "article", "article_id": str(r["Article ID"]),
            "headline": r.get("Headline", ""), "publication_date": r.get("Date", ""),
            "canonical_url": r.get("Canonical Asahi URL", ""),
            "annotator": r.get("Annotator ID", "Assistant draft — user review"),
            "codebook": r.get("Codebook version", "v0.2"),
            "scope_fit": r.get("Research-scope fit", ""),
            "scope_rationale": r.get("Scope rationale / evidence IDs", ""),
            "scope_confidence": r.get("Scope confidence", ""),
            "primary_domain": r.get("Primary subject domain", ""),
            "secondary_domains": [x.strip() for x in re.split(r"[|;]", str(r.get("Secondary subject domains", ""))) if x.strip()],
            "thematic_relevance": r.get("Thematic relevance", ""),
            "relevance_rationale": r.get("Relevance rationale / evidence IDs", ""),
            "relevance_confidence": r.get("Relevance confidence", ""),
            "narrative_suitability": r.get("Narrative suitability", ""),
            "suitability_rationale": r.get("Suitability rationale / evidence IDs", ""),
            "suitability_confidence": r.get("Suitability confidence", ""),
            "uncertainty": r.get("Uncertainty / extraction issues", ""),
            "adjudication": {"scope_fit": r.get("Adjudicated scope fit", ""), "primary_domain": r.get("Adjudicated primary domain", ""), "relevance": r.get("Adjudicated relevance", ""), "suitability": r.get("Adjudicated suitability", ""), "rationale": r.get("Adjudication rationale", "")},
            "draft_status": "Assistant draft — unreviewed",
        })
    for r in paras:
        if not r.get("Segment ID"):
            continue
        theme_labels = {col: r.get(col, "Unclear") or "Unclear" for col in THEMES}
        feature_labels = {col: r.get(col, "Unclear") or "Unclear" for col in FEATURES}
        themes = [THEMES[k] for k, v in theme_labels.items() if yes(v)]
        features = [FEATURES[k] for k, v in feature_labels.items() if yes(v)]
        converted.append({
            "record_type": "paragraph", "article_id": str(r.get("Article ID", "")),
            "headline": r.get("Headline", ""), "publication_date": r.get("Date", ""),
            "canonical_url": r.get("Canonical Asahi URL", ""),
            "paragraph_index": int(float(r.get("Paragraph index", "0") or 0)),
            "segment_id": r["Segment ID"], "text": r.get("Source paragraph — verbatim", ""),
            "annotator": r.get("Annotator ID", "Assistant draft — user review"),
            "codebook": r.get("Codebook version", "v0.2"),
            "primary_role": r.get("Primary narrative role", "Uncertain"),
            "secondary_role": r.get("Secondary narrative role") or None,
            "confidence": r.get("Confidence", ""), "uncertainty": yes(r.get("Uncertainty?", "No")),
            "uncertainty_note": r.get("Uncertainty note", ""),
            "evidence_sentence_ids": split_ids(r.get("Evidence sentence IDs", "")),
            "evidence_text": r.get("Evidence text — verbatim", ""),
            "themes": themes, "theme_labels": theme_labels,
            "no_target_theme": "Yes" if yes(r.get("theme_no_target_theme_evident", "No")) else "No",
            "rhetorical_features": features, "rhetorical_feature_labels": feature_labels,
            "note": r.get("Annotation notes", ""), "draft_status": "Assistant draft — unreviewed",
        })
    for r in edges:
        if not r.get("Source segment ID") or not r.get("Target segment ID"):
            continue
        converted.append({
            "record_type": "relationship", "article_id": str(r.get("Article ID", "")),
            "source_segment_id": r["Source segment ID"], "target_segment_id": r["Target segment ID"],
            "relationship_type": r.get("Primary relationship type", ""),
            "secondary_relationship_type": r.get("Secondary relationship type (optional)", ""),
            "temporal_attribute": r.get("Temporal attribute", ""), "scale_shift_attribute": r.get("Scale-shift attribute", ""),
            "direction": r.get("Direction note · source → target", ""),
            "evidence_text": r.get("Supporting sentence IDs / quote · verbatim", ""),
            "confidence": r.get("Confidence", ""), "uncertainty": yes(r.get("Uncertainty?", "No")),
            "uncertainty_note": r.get("Uncertainty note", ""),
            "annotator": r.get("Annotator ID", "Assistant draft — user review"),
            "codebook": r.get("Codebook version", "v0.2"),
            "edge_status": "Positive candidate edge — unreviewed; no edge is not a negative label.",
            "draft_status": "Assistant draft — unreviewed",
        })
    return converted


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    approved_rows = read_jsonl(APPROVED)
    approved = {str(r["Article ID"]): r for r in approved_rows}
    source_rows = read_jsonl(MASTER)
    source = {r["canonical_url"].rstrip("/").split("/")[-1]: r for r in source_rows}
    sheets = workbook_sheets(PILOT)
    records = convert_pilot(sheets)
    for batch in sorted(OUT.glob("annotation_batch_*.jsonl")):
        records.extend(read_jsonl(batch))

    # Add exact source paragraphs to incremental records and standardize status.
    # Normalize out-of-codebook draft values and retain an audit trail.
    normalization_events = []
    valid_roles = {
        "Opening / Framing", "Narrative Development / Evidence",
        "Lived Reality of Violence / Suffering", "Reflection / Interpretation",
        "Message / Present Relevance", "Other", "Mixed", "Uncertain",
    }
    valid_features = set(FEATURES.values())
    valid_domains = {
        "War and armed conflict", "Humanitarian crises", "Natural disasters",
        "Historical suffering", "Social tragedies", "Other relevant subject",
    }
    valid_relations = {
        "Historical analogy", "Thematic continuity", "Contrast",
        "Cause and consequence", "Ethical generalisation",
        "Personal-to-collective transition", "Past-to-present connection",
    }
    for r in records:
        aid = r.get("article_id", "")
        r["draft_status"] = "Assistant draft — unreviewed"
        r.setdefault("codebook", "v0.2")
        if r.get("record_type") == "article":
            secondary = r.get("secondary_domains", [])
            if isinstance(secondary, str):
                secondary = [x.strip() for x in re.split(r"[|;]", secondary) if x.strip()]
            invalid_domains = [x for x in secondary if x not in valid_domains]
            if invalid_domains:
                normalization_events.append({"record_type": "article", "article_id": aid, "unit_id": aid, "field": "secondary_domains", "original_value": " | ".join(invalid_domains), "normalized_value": " | ".join(x for x in secondary if x in valid_domains), "reason": "Retained only codebook domain labels; original value logged for review."})
            if r.get("primary_domain") == "Historical memory":
                normalization_events.append({"record_type": "article", "article_id": aid, "unit_id": aid, "field": "primary_domain", "original_value": "Historical memory", "normalized_value": "Historical suffering", "reason": "Mapped the legacy pilot label to the current controlled subject-domain label."})
                r["primary_domain"] = "Historical suffering"
            # User-approved 2026-12-20: map legacy non-codebook scope values.
            legacy_scope = {"Outside scope": "Out of scope", "Borderline / review": "Unclear"}
            if r.get("scope_fit") in legacy_scope:
                normalization_events.append({"record_type": "article", "article_id": aid, "unit_id": aid, "field": "scope_fit", "original_value": r["scope_fit"], "normalized_value": legacy_scope[r["scope_fit"]], "reason": "User-approved mapping (2026-12-20) of a legacy non-codebook scope value to the controlled v0.2 label."})
                r["scope_fit"] = legacy_scope[r["scope_fit"]]
            r["secondary_domains"] = [x for x in secondary if x in valid_domains]
        if r.get("record_type") == "paragraph":
            pid = r.get("segment_id", "")
            # User-approved 2026-12-20: boilerplate rows marked Other with no
            # theme tags and no_target_theme=Yes cannot carry a positive theme label.
            tl = r.get("theme_labels") or {}
            if r.get("primary_role") == "Other" and not r.get("themes") and r.get("no_target_theme") == "Yes" and any(v == "Yes" for v in tl.values()):
                for key in [k for k, v in tl.items() if v == "Yes"]:
                    normalization_events.append({"record_type": "paragraph", "article_id": aid, "unit_id": pid, "field": key, "original_value": "Yes", "normalized_value": "No", "reason": "User-approved correction (2026-12-20): boilerplate paragraph labelled Other with no theme tags and no_target_theme=Yes; the positive theme flag contradicted both."})
                    tl[key] = "No"
            # Keep the extensible detail of pilot labels while making the
            # theme itself a stable controlled value for analysis.
            themes = list(r.get("themes", []) or [])
            details = list(r.get("other_suffering_subtypes", []) or [])
            normalized_themes = []
            for theme in themes:
                prefix = "Other suffering (describe):"
                if isinstance(theme, str) and theme.startswith(prefix):
                    detail = theme[len(prefix):].strip()
                    if detail and detail not in details:
                        details.append(detail)
                    if "Other suffering (describe)" not in normalized_themes:
                        normalized_themes.append("Other suffering (describe)")
                elif theme not in normalized_themes:
                    normalized_themes.append(theme)
            if normalized_themes != themes or details != r.get("other_suffering_subtypes", []):
                normalization_events.append({"record_type": "paragraph", "article_id": aid, "unit_id": pid, "field": "themes/other_suffering_subtypes", "original_value": " | ".join(str(x) for x in themes), "normalized_value": " | ".join(normalized_themes) + ("; details: " + " | ".join(details) if details else ""), "reason": "Separated descriptive ‘Other suffering’ subtypes from the controlled theme label; retained all subtype wording."})
                r["themes"] = normalized_themes
                r["other_suffering_subtypes"] = details
            # Older incremental drafts used display labels as dictionary keys;
            # the review dataset uses stable codebook IDs for every dimension.
            for field, label_map in (("theme_labels", THEMES), ("rhetorical_feature_labels", FEATURES)):
                label_reverse = {label: key for key, label in label_map.items()}
                original_labels = r.get(field, {}) or {}
                normalized_labels = {}
                no_theme_label = None
                for key, value in original_labels.items():
                    if key in label_map:
                        normalized_key = key
                    elif key in label_reverse:
                        normalized_key = label_reverse[key]
                    elif key.lower() in {"no target theme evident", "no theme evident"} and field == "theme_labels":
                        no_theme_label = value
                        continue
                    else:
                        continue
                    normalized_labels[normalized_key] = value
                for key in label_map:
                    normalized_labels.setdefault(key, "Unclear")
                if normalized_labels != original_labels:
                    normalization_events.append({"record_type": "paragraph", "article_id": aid, "unit_id": pid, "field": field, "original_value": " | ".join(original_labels.keys()), "normalized_value": " | ".join(normalized_labels.keys()), "reason": "Converted display-name keys to stable codebook IDs and filled missing dimensions as Unclear."})
                    r[field] = normalized_labels
                if no_theme_label is not None:
                    r["no_target_theme"] = no_theme_label
            primary = r.get("primary_role", "")
            if primary not in valid_roles:
                replacement = "Message / Present Relevance" if pid == "14429291-P008" and primary == "Contrast" else "Uncertain"
                normalization_events.append({"record_type": "paragraph", "article_id": aid, "unit_id": pid, "field": "primary_role", "original_value": primary, "normalized_value": replacement, "reason": "This passage turns a remembered peaceful scene into present-day relevance." if replacement != "Uncertain" else "Primary role was outside the codebook; set Uncertain for human review."})
                r["primary_role"] = replacement
            secondary_role = r.get("secondary_role")
            if secondary_role and secondary_role not in valid_roles:
                normalization_events.append({"record_type": "paragraph", "article_id": aid, "unit_id": pid, "field": "secondary_role", "original_value": secondary_role, "normalized_value": "", "reason": "Value was outside the narrative-role codebook; original retained in this audit log."})
                r["secondary_role"] = None
            original_features = list(r.get("rhetorical_features", []))
            invalid_features = [x for x in original_features if x not in valid_features]
            if invalid_features:
                cleaned_features = [x for x in original_features if x in valid_features]
                normalization_events.append({"record_type": "paragraph", "article_id": aid, "unit_id": pid, "field": "rhetorical_features", "original_value": " | ".join(invalid_features), "normalized_value": "", "reason": "Value was outside the rhetorical-feature codebook; original retained in this audit log."})
                r["rhetorical_features"] = cleaned_features
                labels = r.get("rhetorical_feature_labels", {})
                for key, label in FEATURES.items():
                    labels[key] = "Yes" if label in cleaned_features else (labels.get(key) if labels.get(key) in {"Unclear", "Unknown"} else "No")
                r["rhetorical_feature_labels"] = labels
                note = r.get("note", "")
                r["note"] = (note + " " if note else "") + "Contrast is not a rhetorical-feature label in codebook v0.2; its interpretive or relational role is retained in the note/edge where applicable."
        if r.get("record_type") == "paragraph" and aid in source:
            idx = int(r.get("paragraph_index", 0))
            parts = source[aid]["body"].split("\n\n")
            if 1 <= idx <= len(parts):
                r["text"] = parts[idx - 1]
                # Evidence in the pilot workbook sometimes used a paragraph
                # ID but left the verbatim quote column blank. Preserve the
                # source paragraph verbatim as reviewable evidence instead
                # of leaving a field silently empty. The granularity flag
                # makes clear that annotators still need to narrow it to
                # sentence spans during adjudication.
                if not r.get("evidence_text"):
                    r["evidence_text"] = parts[idx - 1]
                    normalization_events.append({"record_type": "paragraph", "article_id": aid, "unit_id": pid, "field": "evidence_text", "original_value": "", "normalized_value": "Exact source paragraph text", "reason": "Filled blank pilot evidence from the stable paragraph ID; this is paragraph-level evidence and still needs sentence-level narrowing during human review."})
                r["evidence_granularity"] = "Paragraph-level verbatim evidence; sentence span pending human review"
        if r.get("record_type") == "relationship" and r.get("relationship_type") not in valid_relations:
            original = r.get("relationship_type", "")
            replacement = "Thematic continuity"
            if original == "Moral questioning" and aid in {"15231931", "15497615"}:
                replacement = "Ethical generalisation"
            normalization_events.append({"record_type": "relationship", "article_id": aid, "unit_id": f"{r.get('source_segment_id', '')}->{r.get('target_segment_id', '')}", "field": "relationship_type", "original_value": original, "normalized_value": replacement, "reason": "Mapped a legacy non-relationship label to a controlled relationship type; retained the explanatory evidence text for human review."})
            r["relationship_type"] = replacement
            r.setdefault("theme_labels", {k: "Unclear" for k in THEMES})
            r.setdefault("rhetorical_feature_labels", {k: "Unclear" for k in FEATURES})
            r.setdefault("no_target_theme", "Unclear")
            r.setdefault("themes", [])
            r.setdefault("rhetorical_features", [])
            r.setdefault("evidence_sentence_ids", [])
            # The pilot workbook used the separate no-target-theme field
            # inconsistently for paragraphs whose eight theme labels were all
            # No. Keep the categorical labels and correct only this logical
            # contradiction, recording every correction for review.
            theme_values = list((r.get("theme_labels") or {}).values())
            if not r.get("themes") and theme_values and all(v == "No" for v in theme_values) and r.get("no_target_theme") != "Yes":
                normalization_events.append({"record_type": "paragraph", "article_id": aid, "unit_id": pid, "field": "no_target_theme", "original_value": str(r.get("no_target_theme", "")), "normalized_value": "Yes", "reason": "All eight target-theme labels are No and no positive theme tags are recorded; corrected the inconsistent no-target indicator while preserving the raw labels in the pilot workbook."})
                r["no_target_theme"] = "Yes"
            elif any(v == "Yes" for v in theme_values) and r.get("no_target_theme") != "No":
                normalization_events.append({"record_type": "paragraph", "article_id": aid, "unit_id": pid, "field": "no_target_theme", "original_value": str(r.get("no_target_theme", "")), "normalized_value": "No", "reason": "At least one target-theme label is Yes; corrected the inconsistent no-target indicator while preserving the raw labels in the pilot workbook."})
                r["no_target_theme"] = "No"
        if r.get("record_type") == "article" and aid in approved:
            r.setdefault("headline", approved[aid].get("Headline", ""))
            r.setdefault("publication_date", approved[aid].get("Publication date", ""))
            r.setdefault("canonical_url", approved[aid].get("Original Asahi URL", ""))
            r["screening_conflict_cue"] = approved[aid].get("Conflict category (screening cue)", "")
            r["screening_keywords"] = approved[aid].get("Keywords responsible for selection", "")
            r["source_provenance"] = approved[aid].get("Source provenance", [])

    # Keep only one current record per unique unit; later batch rows supersede earlier rows.
    unique = {}
    for r in records:
        if r["record_type"] == "article": key = ("article", r.get("article_id"))
        elif r["record_type"] == "paragraph": key = ("paragraph", r.get("segment_id"))
        else: key = ("relationship", r.get("article_id"), r.get("source_segment_id"), r.get("target_segment_id"), r.get("relationship_type"))
        unique[key] = r
    records = list(unique.values())
    records.sort(key=lambda r: (r.get("article_id", ""), {"article": 0, "paragraph": 1, "relationship": 2}[r["record_type"]], r.get("paragraph_index", 0), r.get("source_segment_id", ""), r.get("target_segment_id", "")))

    # Verify every annotation key belongs to the approved corpus and every segment/edge resolves.
    para_by_id = {r["segment_id"]: r for r in records if r["record_type"] == "paragraph"}
    for r in records:
        aid = r.get("article_id", "")
        if aid not in approved:
            raise ValueError(f"Annotation outside approved corpus: {aid}")
        if r["record_type"] == "relationship":
            if r.get("source_segment_id") not in para_by_id or r.get("target_segment_id") not in para_by_id:
                raise ValueError(f"Unresolved relationship endpoint: {r}")
            # Legacy pilot edges often carried one quote in a single evidence
            # field but did not distinguish source and target support. Preserve
            # that original quote while adding exact paragraph-level context
            # from the source records so each directed edge is independently
            # auditable. Human review can later narrow these spans to sentences.
            source_text = para_by_id[r["source_segment_id"]].get("text", "")
            target_text = para_by_id[r["target_segment_id"]].get("text", "")
            missing_pair = not r.get("source_evidence_text") or not r.get("target_evidence_text")
            if missing_pair:
                r["source_evidence_text"] = r.get("source_evidence_text") or source_text
                r["target_evidence_text"] = r.get("target_evidence_text") or target_text
                if not r.get("evidence_sentence_ids"):
                    r["evidence_sentence_ids"] = [r["source_segment_id"] + "-S01", r["target_segment_id"] + "-S01"]
                r["evidence_text"] = r["source_evidence_text"] + " || " + r["target_evidence_text"]
                note = "Source/target evidence expanded to exact source paragraphs; human review should narrow to the shortest supporting sentence(s) where feasible."
                existing_note = r.get("uncertainty_note", "")
                if note not in existing_note:
                    r["uncertainty_note"] = (existing_note + " " if existing_note else "") + note
                normalization_events.append({"record_type": "relationship", "article_id": aid, "unit_id": f"{r['source_segment_id']}->{r['target_segment_id']}", "field": "source_evidence_text,target_evidence_text", "original_value": "Missing paired endpoint evidence", "normalized_value": "Exact source and target paragraph text; sentence-level narrowing pending human review", "reason": "Enriched legacy pilot edge from its stable source segment IDs; the original combined quote is preserved in the source workbook, and this remains an unreviewed draft."})
    # Codebook v0.3 (2026-12-20, user decision): separate article-level war-focus
    # rating, built by dataset_reconciliation/build_war_focus_v03.py. Merged here
    # when present so the JSONL, CSV and workbook carry it; suffering relevance is unchanged.
    war_focus_path = OUT / "war_focus_ratings_v03.jsonl"
    if war_focus_path.exists():
        wf = {x["article_id"]: x for x in read_jsonl(war_focus_path)}
        for r in records:
            if r["record_type"] == "article" and r["article_id"] in wf:
                x = wf[r["article_id"]]
                for k in ("war_focus", "war_focus_rationale", "war_focus_confidence", "war_focus_evidence_ids", "war_focus_boundary_flag", "adjudication_war_focus"):
                    r[k] = x.get(k, "")
                r["war_focus_draft_status"] = x.get("draft_status", "")
    out_jsonl = OUT / "draft_annotations_current.jsonl"
    out_jsonl.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records), encoding="utf-8")

    art = {r["article_id"] for r in records if r["record_type"] == "article"}
    paras_by_article = {}
    edge_by_article = {}
    for r in records:
        if r["record_type"] == "paragraph": paras_by_article[r["article_id"]] = paras_by_article.get(r["article_id"], 0) + 1
        if r["record_type"] == "relationship": edge_by_article[r["article_id"]] = edge_by_article.get(r["article_id"], 0) + 1
    with (OUT / "annotation_coverage.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Article ID", "Headline", "Date", "Expected paragraphs", "Draft paragraphs", "Article labels present", "Positive edge drafts", "Relationship scan status", "Article and paragraph status"])
        for aid, row in approved.items():
            expected = source.get(aid, {}).get("paragraph_count", 0)
            observed = paras_by_article.get(aid, 0)
            complete = aid in art and observed == expected
            edge_status = "Positive edge candidates drafted; scan still needs review" if edge_by_article.get(aid, 0) else ("No positive edge recorded in current draft; scan unreviewed" if complete else "Not drafted")
            w.writerow([aid, row.get("Headline", ""), row.get("Publication date", ""), expected, observed, "Yes" if aid in art else "No", edge_by_article.get(aid, 0), edge_status, "Article and paragraphs drafted" if complete else "In progress / not fully drafted"])

    # Make the nested JSONL drafts convenient to inspect in spreadsheet software.
    def dump(value):
        if isinstance(value, (list, dict)):
            return json.dumps(value, ensure_ascii=False)
        return value if value is not None else ""

    article_cols = ["article_id", "headline", "publication_date", "canonical_url", "screening_conflict_cue", "screening_keywords", "source_provenance", "annotator", "codebook", "scope_fit", "scope_rationale", "scope_confidence", "primary_domain", "secondary_domains", "thematic_relevance", "relevance_rationale", "relevance_confidence", "narrative_suitability", "suitability_rationale", "suitability_confidence", "war_focus", "war_focus_rationale", "war_focus_confidence", "war_focus_evidence_ids", "war_focus_boundary_flag", "adjudication_war_focus", "war_focus_draft_status", "uncertainty", "draft_status"]
    para_cols = ["article_id", "headline", "publication_date", "canonical_url", "paragraph_index", "segment_id", "text", "annotator", "codebook", "primary_role", "secondary_role", "confidence", "uncertainty", "uncertainty_note", "no_target_theme", "other_suffering_subtypes", *THEMES.keys(), *FEATURES.keys(), "evidence_sentence_ids", "evidence_text", "evidence_granularity", "note", "draft_status"]
    edge_cols = ["article_id", "source_segment_id", "source_evidence_text", "target_segment_id", "target_evidence_text", "relationship_type", "secondary_relationship_type", "temporal_attribute", "scale_shift_attribute", "direction", "evidence_sentence_ids", "evidence_text", "confidence", "uncertainty", "uncertainty_note", "annotator", "codebook", "edge_status", "draft_status"]
    tables = {
        "article_labels_draft.csv": ([r for r in records if r["record_type"] == "article"], article_cols),
        "paragraph_labels_draft.csv": ([r for r in records if r["record_type"] == "paragraph"], para_cols),
        "relationship_edges_draft.csv": ([r for r in records if r["record_type"] == "relationship"], edge_cols),
    }
    for filename, (items, columns) in tables.items():
        with (OUT / filename).open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore")
            w.writeheader()
            for item in items:
                row = {key: dump(item.get(key, "")) for key in columns}
                for key in THEMES:
                    row[key] = item.get("theme_labels", {}).get(key, "Unclear")
                for key in FEATURES:
                    row[key] = item.get("rhetorical_feature_labels", {}).get(key, "Unclear")
                w.writerow(row)
    with (OUT / "schema_normalization_log.csv").open("w", encoding="utf-8-sig", newline="") as f:
        columns = ["record_type", "article_id", "unit_id", "field", "original_value", "normalized_value", "reason"]
        w = csv.DictWriter(f, fieldnames=columns)
        w.writeheader()
        w.writerows(normalization_events)
    print(f"approved_articles={len(approved)} article_label_rows={sum(r['record_type']=='article' for r in records)} paragraph_label_rows={len(para_by_id)} relationship_edge_rows={sum(r['record_type']=='relationship' for r in records)}")
    print(f"wrote={out_jsonl} coverage={OUT / 'annotation_coverage.csv'} and 3 spreadsheet-friendly CSV tables")


if __name__ == "__main__":
    main()
