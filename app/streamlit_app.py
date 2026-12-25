"""WarNarrative model explorer (Stage 8).

Run from the repository root:
    pip install -r app/requirements.txt
    streamlit run app/streamlit_app.py

Pages
  * Article explorer: pick an article; see each paragraph's approved role and themes next to the
    model's out-of-fold predictions, the model's evidence paragraphs for war focus, and the
    annotated vs predicted paragraph links.
  * Model results: the metrics of Stages 1-6 side by side, plus the error-analysis report.
All predictions shown are OUT-OF-FOLD: each article was scored by a model that never saw it.
Scores are agreement with AI-drafted, researcher-approved labels, not independent human gold.
"""
import csv
import json
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "modeling"))
import common as C  # noqa: E402
from stage5_article import load_oof  # noqa: E402

S2 = os.environ.get("WN_STAGE2_MODEL", "deberta-v3-xsmall")   # role predictions (fine-tuned)
THEMES = os.environ.get("WN_THEME_MODEL", "minilm-frozen")    # theme predictions (frozen encoder)
RES = C.RES
st.set_page_config(page_title="WarNarrative model explorer", layout="wide")


@st.cache_resource
def data():
    arts, paras, edges, fold_of = C.load()
    tk = C.theme_keys(paras)
    o2 = load_oof(S2, THEMES)
    ix = {s: i for i, s in enumerate(o2["sid"])}
    s3p = RES / "stage3" / "oof.npz"
    crf = {}
    if s3p.exists():
        d = dict(np.load(s3p))
        if "bigru_crf" in d:
            crf = dict(zip(d["sid"], d["bigru_crf"]))
    s5 = {r["article_id"]: r for r in csv.DictReader((RES / "stage5" / "predictions.csv").open(encoding="utf-8"))}
    links = pd.read_csv(RES / "stage4" / "pair_scores.csv.gz", dtype={"article_id": str})
    types = pd.read_csv(RES / "stage4" / "relation_type_predictions.csv", dtype={"article_id": str})
    links = links.merge(types[["source", "target", "predicted_type"]], on=["source", "target"], how="left")
    return arts, paras, edges, fold_of, tk, o2, ix, crf, s5, links


def metric(path):
    p = RES / path
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


arts, paras, edges, fold_of, tk, o2, ix, crf, s5, links = data()
by = C.by_article(paras)
page = st.sidebar.radio("Page", ["Article explorer", "Model results"])
st.sidebar.caption("Predictions are out-of-fold. Scores = agreement with AI-drafted, researcher-approved labels.")

if page == "Article explorer":
    q = st.sidebar.text_input("Search headlines")
    wf = st.sidebar.multiselect("Approved war focus", C.LEVELS, default=C.LEVELS)
    only_miss = st.sidebar.checkbox("Only articles where the model's war focus differs")
    ids = [a for a in sorted(arts, key=lambda a: arts[a]["publication_date"])
           if q.lower() in arts[a]["headline"].lower() and arts[a]["war_focus"] in wf
           and (not only_miss or s5[a]["war_focus_pred"] != arts[a]["war_focus"])]
    st.sidebar.write(f"{len(ids)} articles")
    if not ids:
        st.info("No article matches."); st.stop()
    a = st.selectbox("Article", ids, format_func=lambda a: f"{arts[a]['publication_date']} · {arts[a]['headline']}")
    art, ps, pr5 = arts[a], by[a], s5[a]
    st.markdown(f"### {art['headline']}\n{art['publication_date']} · [{art['canonical_url']}]({art['canonical_url']}) · fold {fold_of[a]}")
    st.dataframe(pd.DataFrame([{"label": key.replace("_", " "), "approved": pr5[key], "model (out-of-fold)": pr5[key + "_pred"],
                                "model confidence": f"{float(pr5[key + '_pred_confidence']):.0%}",
                                "agree": "yes" if pr5[key] == pr5[key + "_pred"] else "no"}
                               for key in ["war_focus", "thematic_relevance", "narrative_suitability"]]), hide_index=True)
    war_j = tk.index("theme_war_armed_conflict")
    rows = []
    for p in ps:
        i = ix[p["segment_id"]]
        th_pred = [t.replace("theme_", "").split("_")[0] for j, t in enumerate(tk) if o2["theme_pred"][i, j]]
        th_gold = [t.replace("theme_", "").split("_")[0] for t in tk if p["theme_labels"][t] == "Yes"]
        rows.append({"#": int(p["paragraph_index"]), "text": p["text"],
                     "approved role": C.ROLE_SHORT[C.ROLES.index(p["primary_role"])] if p["primary_role"] in C.ROLES else p["primary_role"],
                     "model role": C.ROLE_SHORT[int(o2["role"][i].argmax())],
                     "BiGRU+CRF role": C.ROLE_SHORT[int(crf[p["segment_id"]])] if p["segment_id"] in crf else "",
                     "war prob": round(float(o2["themes"][i, war_j]), 2),
                     "approved themes": ", ".join(th_gold), "model themes": ", ".join(th_pred)})
    df = pd.DataFrame(rows)
    top = set(df.nlargest(3, "war prob")["#"])
    gold_ev = {int(s.split("-P")[1]) for s in art.get("war_focus_evidence_ids") or []}
    df["evidence"] = ["model+approved" if r in top and r in gold_ev else "model" if r in top else "approved" if r in gold_ev else "" for r in df["#"]]
    st.markdown("#### Paragraphs: approved vs predicted")
    st.caption("'evidence' marks the model's top-3 war-focus evidence paragraphs and the annotated evidence.")
    st.dataframe(df.style.format({"war prob": "{:.2f}"}).apply(lambda r: ["background-color: #fde2e1" if r["approved role"] != r["model role"] else "" for _ in r], axis=1),
                 use_container_width=True, hide_index=True, height=min(800, 60 + 38 * len(df)))
    st.markdown("#### Paragraph links")
    L = links[links.article_id == a].copy()
    k = int(L.annotated.sum())
    L["source"] = L.source.str.split("-P").str[1].astype(int); L["target"] = L.target.str.split("-P").str[1].astype(int)
    topk = L.nlargest(max(k, 1), "score_gboost")
    c1, c2 = st.columns(2)
    c1.markdown(f"**Annotated links ({k})**")
    c1.dataframe(L[L.annotated == 1][["source", "target", "annotated_type", "predicted_type", "score_gboost"]], hide_index=True)
    c2.markdown(f"**Model's top {len(topk)} links**")
    c2.dataframe(topk[["source", "target", "score_gboost", "annotated", "annotated_type"]], hide_index=True)
    c2.caption(f"{int(topk.annotated.sum())} of {len(topk)} are annotated links.")
else:
    st.markdown("## Model results")
    st.caption("All scores: 5-fold cross-validation grouped by article; agreement with AI-drafted, researcher-approved labels.")
    m1, m2, m3, m4, m5, m6 = (metric("stage1_metrics.json"), metric(f"stage2/{S2}/metrics.json"), metric("stage3/metrics.json"),
                             metric("stage4/metrics.json"), metric("stage5/metrics.json"), metric("stage6/metrics.json"))
    st.markdown("### Paragraph roles")
    rows = []
    if m1:
        for k_, v in m1["summary"].items():
            if k_.startswith("role"):
                rows.append({"model": f"Stage 1 {k_}", "macro-F1": v["macro_f1"]})
    m2b = metric("stage2/minilm-frozen/metrics.json")
    if m2:
        rows.append({"model": f"Stage 2 fine-tuned {m2['model']}", "macro-F1": m2["role_macro_f1"]})
    if m2b:
        rows.append({"model": "Stage 2b frozen MiniLM + logistic regression", "macro-F1": m2b["role_macro_f1"]})
    if m3:
        for k_ in ("independent", "bigru", "bigru_crf"):
            if k_ in m3:
                rows.append({"model": f"Stage 3 {k_} (frozen embeddings)", "macro-F1": m3[k_]["role_macro_f1"]})
    st.dataframe(pd.DataFrame(rows), hide_index=True)
    if m2 and m2b:
        st.markdown("### Themes: fine-tuned (Stage 2) vs frozen encoder (Stage 2b)")
        st.caption("Fine-tuning wins on roles; the frozen encoder wins on themes. The explorer uses each for what it does best.")
        st.dataframe(pd.DataFrame({"fine-tuned F1": m2["theme_f1_per_label"], "frozen F1": m2b["theme_f1_per_label"]})
                     .rename(lambda s: s.replace("theme_", "")))
        st.write({"theme macro-F1 (fine-tuned / frozen)": f"{m2['theme_macro_f1']} / {m2b['theme_macro_f1']}",
                  "feature macro-F1 (fine-tuned / frozen)": f"{m2['feature_macro_f1']} / {m2b['feature_macro_f1']}"})
    if m4:
        st.markdown("### Paragraph links (Stage 4, ranking)")
        st.dataframe(pd.DataFrame({k_: v for k_, v in m4.items() if k_ in ("logreg", "gboost", "baseline_adjacent_first", "baseline_random")}).T)
        rt = m4["relation_type"]
        st.markdown(f"**Relation type** ({rt.get('model', '')}): macro-F1 {rt['macro_f1']}, accuracy {rt.get('accuracy', '')}")
        st.dataframe(pd.DataFrame({"F1": rt["per_type_f1"], "links": rt["support"]}))
    if m5:
        st.markdown("### Article labels from paragraph predictions (Stage 5)")
        st.dataframe(pd.DataFrame({k_: {kk: vv for kk, vv in m5[k_].items() if kk != "distribution"}
                                   for k_ in ("war_focus", "thematic_relevance", "narrative_suitability")}).T)
        st.caption(f"Paragraph source: {m5.get('main_source')}. Macro-F1 by source: {m5.get('comparison_macro_f1')}")
    if m6:
        st.markdown("### Evidence and faithfulness (Stage 6)")
        st.json(m6)
    rep = RES / "stage7" / "ERROR_ANALYSIS.md"
    if rep.exists():
        with st.expander("Error analysis report (Stage 7)"):
            st.markdown(rep.read_text(encoding="utf-8"))
