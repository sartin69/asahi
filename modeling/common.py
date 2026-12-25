"""Shared data loading for the WarNarrative models (Stages 1-8).

Labels are AI-drafted under the project codebook and approved by the researcher
(skim approval plus calibration rulings). They are not independently double-coded,
so every score here measures agreement with the approved annotation.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "outputs" / "full_corpus_annotation" / "draft_annotations_current.jsonl"
FOLDS = ROOT / "modeling" / "splits" / "article_folds.csv"
RES = ROOT / "modeling" / "results"
K = 5

ROLES = ["Opening / Framing", "Narrative Development / Evidence", "Lived Reality of Violence / Suffering",
         "Reflection / Interpretation", "Message / Present Relevance", "Other"]
ROLE_SHORT = ["Opening", "Development", "Lived reality", "Reflection", "Message", "Other"]
LEVELS = ["Central", "Substantial", "Secondary", "Incidental"]
RELS = ["Thematic continuity", "Cause and consequence", "Contrast", "Past-to-present connection",
        "Ethical generalisation", "Historical analogy", "Personal-to-collective transition"]


def load():
    """Return (articles dict, paragraphs list sorted by article/index, edges list, fold_of dict)."""
    recs = [json.loads(l) for l in SRC.open(encoding="utf-8")]
    arts = {r["article_id"]: r for r in recs if r["record_type"] == "article"}
    paras = sorted((r for r in recs if r["record_type"] == "paragraph"),
                   key=lambda r: (r["article_id"], int(r["paragraph_index"])))
    edges = [r for r in recs if r["record_type"] == "relationship"]
    fold_of = {r["article_id"]: int(r["fold"]) for r in csv.DictReader(FOLDS.open(encoding="utf-8"))}
    return arts, paras, edges, fold_of


def theme_keys(paras):
    return list(paras[0]["theme_labels"])


def feature_keys(paras):
    return list(paras[0]["rhetorical_feature_labels"])


def by_article(paras):
    out = {}
    for p in paras:
        out.setdefault(p["article_id"], []).append(p)
    return out
