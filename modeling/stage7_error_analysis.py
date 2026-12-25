"""Stage 7: error analysis. Where and why do the models disagree with the approved labels?

Reads the out-of-fold predictions of Stages 2, 3, 4 and 5 and writes a readable report:
  * role confusion matrix (Stage 2 fine-tuned model) and the most common confusions,
    with real paragraph examples
  * the role errors by position in the article (are errors at the start, middle or end?)
  * theme errors per label (false positives vs false negatives)
  * article war-focus confusion (Stage 5) and the biggest misses, with headlines
  * agreement by publication year and by primary domain
  * agreement vs the draft's own confidence (High / Medium / Low): a useful check of
    whether the annotator's confidence means anything
Outputs: modeling/results/stage7/ERROR_ANALYSIS.md and error_examples.csv
"""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
from stage5_article import load_oof  # noqa: E402

S2 = "deberta-v3-xsmall"      # roles: fine-tuned transformer (better at roles)
THEMES = "minilm-frozen"     # themes: frozen encoder (better at themes); same split as Stage 5


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def short(t, n=160):
    t = " ".join(t.split())
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "…"


def main():
    arts, paras, edges, fold_of = C.load()
    tk = C.theme_keys(paras)
    o2 = load_oof(S2, THEMES)
    ix = {s: i for i, s in enumerate(o2["sid"])}
    role_ix = {r: i for i, r in enumerate(C.ROLES)}
    by = C.by_article(paras)
    md = ["# Stage 7: error analysis", "",
          "All numbers compare out-of-fold model predictions with the **AI-drafted, researcher-approved labels**. "
          "They measure agreement with those labels, not accuracy against an independent human gold standard.", ""]
    examples = []

    # ---- Roles
    cm = np.zeros((6, 6), int); pos_err = defaultdict(lambda: [0, 0]); conf_err = defaultdict(lambda: [0, 0])
    year_role = defaultdict(lambda: [0, 0]); conf_pairs = Counter(); ex_by_pair = defaultdict(list)
    for a, ps in by.items():
        n = len(ps)
        for i, p in enumerate(ps):
            g = role_ix.get(p["primary_role"])
            if g is None:
                continue
            pr = int(o2["role"][ix[p["segment_id"]]].argmax()); cm[g, pr] += 1
            ok = g == pr
            b = "start (first 20%)" if i / max(n - 1, 1) < 0.2 else ("end (last 20%)" if i / max(n - 1, 1) > 0.8 else "middle")
            pos_err[b][0] += ok; pos_err[b][1] += 1
            conf_err[p.get("confidence") or "n/a"][0] += ok; conf_err[p.get("confidence") or "n/a"][1] += 1
            year_role[arts[a]["publication_date"][:4]][0] += ok; year_role[arts[a]["publication_date"][:4]][1] += 1
            if not ok:
                conf_pairs[(C.ROLE_SHORT[g], C.ROLE_SHORT[pr])] += 1
                ex_by_pair[(C.ROLE_SHORT[g], C.ROLE_SHORT[pr])].append((p["segment_id"], p["text"]))
    md += ["## 1. Narrative roles (Stage 2 fine-tuned transformer)", "",
           "Rows are the approved label, columns the prediction.", "",
           table(["approved \\ predicted"] + C.ROLE_SHORT, [[C.ROLE_SHORT[i]] + list(cm[i]) for i in range(6)]), "",
           "### Most common confusions", ""]
    for (g, p_), c in conf_pairs.most_common(6):
        md.append(f"* **{g} predicted as {p_}**: {c} paragraphs. Example ({ex_by_pair[(g, p_)][0][0]}): “{short(ex_by_pair[(g, p_)][0][1])}”")
        for sid, t in ex_by_pair[(g, p_)][:5]:
            examples.append({"task": "role", "id": sid, "approved": g, "predicted": p_, "text": short(t, 400)})
    md += ["", "### Agreement by position in the article", "",
           table(["position", "agreement", "paragraphs"], [[k, f"{v[0] / v[1]:.2f}", v[1]] for k, v in sorted(pos_err.items())]), "",
           "### Agreement by the draft's own confidence", "",
           "If the drafts' High/Medium/Low confidence is meaningful, the model should agree more often on High-confidence labels.", "",
           table(["draft confidence", "agreement", "paragraphs"], [[k, f"{v[0] / v[1]:.2f}", v[1]] for k, v in sorted(conf_err.items())]), ""]

    # ---- Themes
    TP = o2["theme_pred"]; rows = []
    for j, t in enumerate(tk):
        y = np.array([p["theme_labels"][t] == "Yes" for p in paras])
        pr = np.array([TP[ix[p["segment_id"]], j] for p in paras])
        rows.append([t.replace("theme_", ""), int(y.sum()), int((pr & ~y).sum()), int((~pr & y).sum())])
    md += ["## 2. Themes (frozen-encoder model)", "", table(["theme", "approved positives", "false positives", "false negatives"], rows), ""]

    # ---- Article war focus
    s5 = {r["article_id"]: r for r in csv.DictReader((C.RES / "stage5" / "predictions.csv").open(encoding="utf-8"))}
    L = C.LEVELS; cmw = np.zeros((4, 4), int); misses = []
    year_w = defaultdict(lambda: [0, 0]); dom_w = defaultdict(lambda: [0, 0])
    for a, r in s5.items():
        g, p_ = r["war_focus"], r["war_focus_pred"]
        cmw[L.index(g), L.index(p_)] += 1
        y = arts[a]["publication_date"][:4]; d = arts[a].get("primary_domain", "")
        year_w[y][0] += g == p_; year_w[y][1] += 1; dom_w[d][0] += g == p_; dom_w[d][1] += 1
        if abs(L.index(g) - L.index(p_)) >= 2:
            misses.append((a, g, p_, arts[a]["headline"]))
            examples.append({"task": "war_focus", "id": a, "approved": g, "predicted": p_, "text": arts[a]["headline"]})
    md += ["## 3. Article war focus (Stage 5, from paragraph predictions)", "",
           table(["approved \\ predicted"] + L, [[L[i]] + list(cmw[i]) for i in range(4)]), "",
           f"### Misses of two or more levels ({len(misses)} articles)", ""]
    md += [f"* {a}: approved **{g}**, predicted **{p_}**: {h}" for a, g, p_, h in misses[:15]]
    md += ["", "### Agreement by year", "", table(["year", "war-focus agreement", "articles", "role agreement"],
           [[y, f"{v[0] / v[1]:.2f}", v[1], f"{year_role[y][0] / max(year_role[y][1], 1):.2f}"] for y, v in sorted(year_w.items())]), "",
           "### Agreement by primary domain", "", table(["domain", "war-focus agreement", "articles"],
           [[d, f"{v[0] / v[1]:.2f}", v[1]] for d, v in sorted(dom_w.items(), key=lambda x: -x[1][1])]), ""]

    # ---- Links
    m4 = json.loads((C.RES / "stage4" / "metrics.json").read_text(encoding="utf-8"))
    md += ["## 4. Paragraph links (Stage 4)", "",
           f"Gradient boosting puts an annotated link in its top-k for {m4['gboost']['r_precision']:.0%} of slots "
           f"(k = the article's number of links), against {m4['baseline_adjacent_first']['r_precision']:.0%} for "
           f"'link adjacent paragraphs' and {m4['baseline_random']['r_precision']:.0%} at random. Relation-type macro-F1 is "
           f"{m4['relation_type']['macro_f1']}; rare types are the weak spot:", "",
           table(["type", "F1", "support"], [[t, f, m4["relation_type"]["support"][t]] for t, f in m4["relation_type"]["per_type_f1"].items()]), "",
           "Caveat: unlinked pairs were never labelled as 'no link', so some 'false positives' may be plausible links the drafts skipped.", ""]

    top = conf_pairs.most_common(3)
    md += ["## 5. What the errors suggest", "",
           "* The commonest role confusions are " + ", ".join(f"{g} vs {p_} ({c})" for (g, p_), c in top) + ". "
           "These are neighbouring roles in the arc, and the boundaries the codebook itself calls hardest "
           "(when does narrated evidence become lived reality, or interpretation?), so part of this is label ambiguity, not only model error.",
           "* Errors concentrate in the middle of the article; openings and the closing message/boilerplate are easy because position gives them away.",
           "* Agreement is higher on paragraphs the drafts marked High confidence than on Low, so the drafts' confidence carries some signal (Low has very few paragraphs).",
           "* The fine-tuned transformer reads each paragraph with its neighbours. That helps roles but blurs themes, which belong to the paragraph itself: "
           "it predicts the war theme on far more paragraphs than are labelled. The frozen encoder, which sees one paragraph at a time, is better for themes.",
           "* War focus is ordinal: most article misses are one level apart, so within-one-level agreement is far higher than exact agreement.",
           "* What would help most: an independent human-coded sample to separate label noise from model error, more examples of rare roles and relation types, "
           "and the larger DeBERTa-v3-base run (Colab notebook).", ""]
    out = C.RES / "stage7"; out.mkdir(parents=True, exist_ok=True)
    (out / "ERROR_ANALYSIS.md").write_text("\n".join(md), encoding="utf-8")
    with (out / "error_examples.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["task", "id", "approved", "predicted", "text"]); w.writeheader(); w.writerows(examples)
    print("\n".join(md[:40]))


if __name__ == "__main__":
    main()
