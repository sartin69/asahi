"""Structural audit of the consolidated full-corpus assistant drafts (no labels are changed).

Checks the handoff's validation list against the read-only source master and approved manifest
and writes outputs/full_corpus_annotation/structural_audit_report.json.
"""
import collections, csv, json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
OUT = R / "outputs" / "full_corpus_annotation"
read = lambda p: [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]
ROLES = {"Opening / Framing", "Narrative Development / Evidence", "Lived Reality of Violence / Suffering", "Reflection / Interpretation", "Message / Present Relevance", "Other", "Mixed", "Uncertain"}
RELS = {"Historical analogy", "Thematic continuity", "Contrast", "Cause and consequence", "Ethical generalisation", "Personal-to-collective transition", "Past-to-present connection"}
DOMS = {"War and armed conflict", "Humanitarian crises", "Natural disasters", "Historical suffering", "Social tragedies", "Other relevant subject"}
SCOPE = {"In scope", "Out of scope", "Unclear"}
REL = {"Central", "Substantial", "Secondary", "Incidental"}
SUIT = {"Strong", "Partial", "Limited", "Unclear"}
YN = {"Yes", "No", "Unclear"}

approved = {x["Article ID"]: x for x in read(R / "dataset_reconciliation/approved_computational_corpus_413.jsonl")}
master = {x["canonical_url"].rstrip("/").split("/")[-1]: x for x in read(R / "dataset_reconciliation/cleaned_master_dataset.jsonl")}
recs = read(OUT / "draft_annotations_current.jsonl")
errors = collections.defaultdict(list)
arts = [r for r in recs if r["record_type"] == "article"]
paras = [r for r in recs if r["record_type"] == "paragraph"]
edges = [r for r in recs if r["record_type"] == "relationship"]

ac = collections.Counter(r["article_id"] for r in arts)
for aid, n in ac.items():
    if n != 1: errors["duplicate_article_rows"].append(aid)
for aid in approved:
    if aid not in ac: errors["missing_article_label"].append(aid)
for aid in ac:
    if aid not in approved: errors["article_not_in_approved_manifest"].append(aid)

seg = {}
for p in paras:
    if p["segment_id"] in seg: errors["duplicate_segment_id"].append(p["segment_id"])
    seg[p["segment_id"]] = p
by_art = collections.defaultdict(list)
for p in paras: by_art[p["article_id"]].append(p)
expected_total = 0
for aid in approved:
    body = master[aid]["body"].split("\n\n"); expected_total += len(body)
    ps = sorted(by_art.get(aid, []), key=lambda p: int(p["paragraph_index"]))
    if len(ps) != len(body): errors["paragraph_count_mismatch"].append(f"{aid}: {len(ps)} vs {len(body)}"); continue
    for i, (p, t) in enumerate(zip(ps, body), 1):
        if int(p["paragraph_index"]) != i or p["segment_id"] != f"{aid}-P{i:03d}": errors["paragraph_id_order"].append(p["segment_id"])
        if p["text"] != t: errors["paragraph_text_not_verbatim"].append(p["segment_id"])

for p in paras:
    sid = p["segment_id"]
    if p.get("primary_role") not in ROLES: errors["invalid_primary_role"].append(sid)
    tl, fl = p.get("theme_labels") or {}, p.get("rhetorical_feature_labels") or {}
    if len(tl) != 8 or any(v not in YN for v in tl.values()): errors["incomplete_theme_fields"].append(sid)
    if len(fl) != 8 or any(v not in YN for v in fl.values()): errors["incomplete_feature_fields"].append(sid)
    if not (p.get("evidence_text") or "").strip(): errors["missing_evidence"].append(sid)
    elif any(part.strip() not in p["text"] for part in p["evidence_text"].split(" || ")): errors["evidence_not_verbatim"].append(sid)
    pos = any(v == "Yes" for v in tl.values())
    if p.get("no_target_theme") == "Yes" and pos: errors["no_target_theme_conflict"].append(sid)
    if not str(p.get("draft_status", "")).startswith("Assistant draft"): errors["not_marked_assistant_draft"].append(sid)

for a in arts:
    aid = a["article_id"]
    if a.get("scope_fit") not in SCOPE or a.get("thematic_relevance") not in REL or a.get("narrative_suitability") not in SUIT: errors["invalid_article_value"].append(aid)
    if a.get("primary_domain") not in DOMS or not set(a.get("secondary_domains") or []) <= DOMS: errors["invalid_domain"].append(aid)
    if not all((a.get(k) or "").strip() for k in ("scope_rationale", "relevance_rationale", "suitability_rationale")): errors["missing_rationale"].append(aid)
    for k in ("scope_evidence_ids", "relevance_evidence_ids", "suitability_evidence_ids"):
        if any(i not in seg for i in (a.get(k) or [])): errors["unresolved_article_evidence_id"].append(f"{aid}:{k}")
    if not str(a.get("draft_status", "")).startswith("Assistant draft"): errors["not_marked_assistant_draft"].append(aid)
    # Codebook v0.3 war-focus rating (present once build_war_focus_v03.py has run).
    if "war_focus" in a or (OUT / "war_focus_ratings_v03.jsonl").exists():
        if a.get("war_focus") not in REL: errors["invalid_war_focus"].append(aid)
        if not (a.get("war_focus_rationale") or "").strip(): errors["missing_war_focus_rationale"].append(aid)
        if any(i not in seg for i in (a.get("war_focus_evidence_ids") or [])): errors["unresolved_war_focus_evidence_id"].append(aid)
        if a.get("adjudication_war_focus"): errors["war_focus_adjudication_not_blank"].append(aid)
        if not str(a.get("war_focus_draft_status", "")).startswith("Assistant draft"): errors["war_focus_not_marked_draft"].append(aid)

for e in edges:
    key = f"{e['source_segment_id']}->{e['target_segment_id']}"
    if e.get("relationship_type") not in RELS: errors["invalid_relationship_type"].append(key)
    s, t = seg.get(e["source_segment_id"]), seg.get(e["target_segment_id"])
    if not s or not t: errors["unresolved_edge_endpoint"].append(key); continue
    if s["article_id"] != e["article_id"] or t["article_id"] != e["article_id"]: errors["cross_article_edge"].append(key)
    if not (e.get("evidence_text") or "").strip(): errors["edge_missing_evidence"].append(key)
    if e.get("source_evidence_text") and e["source_evidence_text"] not in s["text"]: errors["edge_source_text_not_verbatim"].append(key)
    if e.get("target_evidence_text") and e["target_evidence_text"] not in t["text"]: errors["edge_target_text_not_verbatim"].append(key)

cov = list(csv.DictReader((OUT / "annotation_coverage.csv").open(encoding="utf-8-sig")))
if len(cov) != len(approved): errors["coverage_row_count"].append(len(cov))
if sum(int(r["Draft paragraphs"]) for r in cov) != len(paras): errors["coverage_paragraph_total"].append("mismatch")
if sum(int(r["Positive edge drafts"]) for r in cov) != len(edges): errors["coverage_edge_total"].append("mismatch")

report = {
    "approved_articles": len(approved), "article_label_rows": len(arts), "paragraph_rows": len(paras),
    "expected_paragraphs_from_source": expected_total, "relationship_edges": len(edges),
    "articles_remaining": len(approved) - len(ac), "paragraphs_remaining": expected_total - len(paras),
    "distributions": {
        "scope_fit": collections.Counter(a["scope_fit"] for a in arts),
        "thematic_relevance": collections.Counter(a["thematic_relevance"] for a in arts),
        "narrative_suitability": collections.Counter(a["narrative_suitability"] for a in arts),
        "war_focus": collections.Counter(a.get("war_focus", "") for a in arts),
        "primary_domain": collections.Counter(a["primary_domain"] for a in arts),
        "primary_role": collections.Counter(p["primary_role"] for p in paras),
        "relationship_type": collections.Counter(e["relationship_type"] for e in edges),
    },
    "error_counts": {k: len(v) for k, v in errors.items()},
    "error_examples": {k: v[:10] for k, v in errors.items()},
    "passed": not errors,
}
(OUT / "structural_audit_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({k: report[k] for k in report if k not in ("distributions", "error_examples")}, indent=1))
