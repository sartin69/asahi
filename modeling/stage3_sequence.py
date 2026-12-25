"""Stage 3: does modelling the article as a SEQUENCE of paragraphs help predict narrative roles?

Three models on identical inputs (frozen sentence embeddings + relative position) and the
same article-grouped 5 folds:
  A. independent  - logistic regression, each paragraph on its own
  B. BiGRU        - bidirectional GRU over the article's paragraphs, softmax per paragraph
  C. BiGRU + CRF  - same encoder, plus a CRF layer that learns role-to-role transition
                    scores and decodes the best role sequence with Viterbi
If B and C beat A, the column's narrative arc carries information beyond each paragraph.
The CRF trained on all articles also yields a transition matrix: the learned "arc".

Outputs: modeling/results/stage3/{metrics.json, oof.npz, transitions.csv}
"""
import json
import sys
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

EMB = "all-MiniLM-L12-v2"
SEED = 42


def pos_feats(i, n):
    rel = i / max(n - 1, 1)
    v = np.zeros(12, dtype=np.float32)
    v[min(int(rel * 10), 9)] = 1; v[10] = i == 0; v[11] = i == n - 1
    return v


class CRF(nn.Module):
    def __init__(self, n):
        super().__init__()
        self.trans = nn.Parameter(torch.zeros(n, n))      # trans[i, j] = score of tag i -> tag j
        self.start = nn.Parameter(torch.zeros(n)); self.end = nn.Parameter(torch.zeros(n))

    def nll(self, em, y, mask):
        # em: (T, n) emissions for one sequence; y: (T,) tags (-100 = unknown, masked out of the gold path)
        T = em.shape[0]
        alpha = self.start + em[0]
        for t in range(1, T):
            alpha = torch.logsumexp(alpha.unsqueeze(1) + self.trans + em[t].unsqueeze(0), dim=0)
        logZ = torch.logsumexp(alpha + self.end, 0)
        if not mask.all():   # sequences with an unknown tag: marginalise it out of the gold score
            alpha_g = self.start + em[0] + (0 if mask[0] else 0)
            alpha_g = torch.where(torch.arange(em.shape[1]) == y[0], alpha_g, torch.full_like(alpha_g, -1e4)) if mask[0] else alpha_g
            for t in range(1, T):
                nxt = torch.logsumexp(alpha_g.unsqueeze(1) + self.trans + em[t].unsqueeze(0), dim=0)
                alpha_g = torch.where(torch.arange(em.shape[1]) == y[t], nxt, torch.full_like(nxt, -1e4)) if mask[t] else nxt
            gold = torch.logsumexp(alpha_g + self.end, 0)
        else:
            gold = self.start[y[0]] + em[0, y[0]] + sum(self.trans[y[t - 1], y[t]] + em[t, y[t]] for t in range(1, T)) + self.end[y[-1]]
        return logZ - gold

    @torch.no_grad()
    def decode(self, em):
        T = em.shape[0]
        score = self.start + em[0]; back = []
        for t in range(1, T):
            s = score.unsqueeze(1) + self.trans
            back.append(s.argmax(0)); score = s.max(0).values + em[t]
        best = [int((score + self.end).argmax())]
        for b in reversed(back):
            best.append(int(b[best[-1]]))
        return best[::-1]


class Tagger(nn.Module):
    def __init__(self, d, n, crf):
        super().__init__()
        self.gru = nn.GRU(d, 128, batch_first=True, bidirectional=True)
        self.drop = nn.Dropout(0.3)
        self.out = nn.Linear(256, n)
        self.crf = CRF(n) if crf else None

    def emissions(self, x):
        h, _ = self.gru(x.unsqueeze(0))
        return self.out(self.drop(h[0]))


def train_tagger(seqs, crf, epochs=12, seed=SEED):
    torch.manual_seed(seed)
    d = seqs[0][0].shape[1]
    m = Tagger(d, len(C.ROLES), crf)
    opt = torch.optim.Adam(m.parameters(), lr=2e-3, weight_decay=1e-5)
    ce = nn.CrossEntropyLoss(ignore_index=-100)
    rng = np.random.default_rng(seed)
    for ep in range(epochs):
        m.train()
        for i in rng.permutation(len(seqs)):
            x, y = seqs[i]
            x, y = torch.tensor(x), torch.tensor(y)
            em = m.emissions(x)
            if crf:
                loss = m.crf.nll(em, y.clamp(min=0), y >= 0)
            else:
                loss = ce(em, y)
            opt.zero_grad(); loss.backward(); nn.utils.clip_grad_norm_(m.parameters(), 5.0); opt.step()
    return m


def predict_tagger(m, x):
    m.eval()
    with torch.no_grad():
        em = m.emissions(torch.tensor(x))
        if m.crf is not None:
            return m.crf.decode(em), torch.softmax(em, -1).numpy()
        p = torch.softmax(em, -1).numpy()
        return list(p.argmax(1)), p


def main():
    torch.set_num_threads(1)
    arts, paras, _, fold_of = C.load()
    d = np.load(C.RES / "embeddings" / f"{EMB}.npz")
    emb = dict(zip(d["sid"], d["E"]))
    by = C.by_article(paras)
    aids = sorted(by)
    seq = {}
    for a in aids:
        ps = by[a]; n = len(ps)
        x = np.stack([np.concatenate([emb[p["segment_id"]], pos_feats(i, n)]) for i, p in enumerate(ps)]).astype(np.float32)
        y = np.array([C.ROLES.index(p["primary_role"]) if p["primary_role"] in C.ROLES else -100 for p in ps])
        seq[a] = (x, y)
    preds = {name: {} for name in ("independent", "bigru", "bigru_crf")}
    for k in range(C.K):
        tr = [a for a in aids if fold_of[a] != k]; te = [a for a in aids if fold_of[a] == k]
        X = np.concatenate([seq[a][0] for a in tr]); Y = np.concatenate([seq[a][1] for a in tr])
        lr = LogisticRegression(max_iter=3000, class_weight="balanced").fit(X[Y >= 0], Y[Y >= 0])
        for a in te:
            preds["independent"][a] = list(lr.predict(seq[a][0]))
        for name, crf in (("bigru", False), ("bigru_crf", True)):
            m = train_tagger([seq[a] for a in tr], crf)
            for a in te:
                preds[name][a] = predict_tagger(m, seq[a][0])[0]
        print("fold", k, "done", flush=True)
    yt = np.concatenate([seq[a][1] for a in aids]); keep = yt >= 0
    metrics = {}
    for name, pr in preds.items():
        yp = np.concatenate([np.array(pr[a]) for a in aids])
        metrics[name] = {
            "role_macro_f1": round(f1_score(yt[keep], yp[keep], average="macro", labels=list(range(6))), 3),
            "role_accuracy": round(accuracy_score(yt[keep], yp[keep]), 3),
            "per_class_f1": dict(zip(C.ROLE_SHORT, [round(v, 3) for v in f1_score(yt[keep], yp[keep], average=None, labels=list(range(6)))])),
            # arc validity: share of articles whose predicted sequence never puts a Message before the first Development
        }
        print(name, metrics[name], flush=True)
    # Transition matrix of the arc: empirical (from the labels) and learned (CRF on all articles)
    emp = np.zeros((6, 6))
    for a in aids:
        y = [t for t in seq[a][1] if t >= 0]
        for s, t in zip(y, y[1:]):
            emp[s, t] += 1
    full = train_tagger([seq[a] for a in aids], True)
    learned = full.crf.trans.detach().numpy()
    out = C.RES / "stage3"; out.mkdir(parents=True, exist_ok=True)
    with (out / "transitions.csv").open("w", encoding="utf-8") as f:
        f.write("from,to,empirical_count,empirical_prob,crf_score\n")
        for i in range(6):
            for j in range(6):
                f.write(f"{C.ROLE_SHORT[i]},{C.ROLE_SHORT[j]},{int(emp[i, j])},{emp[i, j] / max(emp[i].sum(), 1):.3f},{learned[i, j]:.3f}\n")
    np.savez(out / "oof.npz", aid=np.array(aids), **{name: np.concatenate([np.array(preds[name][a]) for a in aids]) for name in preds},
             sid=np.array([p["segment_id"] for a in aids for p in by[a]]))
    metrics["embedding"] = EMB
    metrics["label_status"] = "Agreement with AI-drafted, researcher-approved labels (not independent human gold)"
    (out / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
