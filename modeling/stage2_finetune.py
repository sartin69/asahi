"""Stage 2: fine-tune a transformer encoder for paragraph roles, themes and rhetorical features.

One multi-task model per fold:
  * narrative role   - 6-way softmax (Mixed/Uncertain paragraphs ignored in this loss)
  * 8 themes         - independent sigmoids (multi-label)
  * 8 features       - independent sigmoids (multi-label)
Input = the paragraph, paired with its context: its position ("paragraph 3 of 17"), the
previous and the next paragraph. Truncation cuts the context, never the target paragraph.

Evaluation uses the same article-grouped 5 folds as Stage 1. Inside each training fold,
10% of articles are held out to pick the best epoch and to tune one decision threshold
per multi-label output, so the test fold is never used for any choice.

CPU default: microsoft/deberta-v3-xsmall, 2 epochs, max 128 tokens (about 10-15 min per fold on 4 cores).
Colab GPU: --model microsoft/deberta-v3-base --epochs 4 --lr 2e-5 --maxlen 192 (see colab_stage2.ipynb).

Usage:
  python modeling/stage2_finetune.py --fold 0          # one fold
  python modeling/stage2_finetune.py --fold all        # all folds, skips finished ones
  python modeling/stage2_finetune.py --summarize       # metrics from the saved predictions
"""
import argparse
import json
import random
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
from sklearn.metrics import f1_score
from transformers import AutoModel, AutoTokenizer, get_linear_schedule_with_warmup

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402


def build_examples(paras):
    by = C.by_article(paras)
    tk, fk = C.theme_keys(paras), C.feature_keys(paras)
    ex = []
    for aid, ps in by.items():
        n = len(ps)
        for i, p in enumerate(ps):
            prev = ps[i - 1]["text"] if i > 0 else "(start of article)"
            nxt = ps[i + 1]["text"] if i < n - 1 else "(end of article)"
            ctx = f"Paragraph {i + 1} of {n}. Before: {prev} After: {nxt}"
            role = C.ROLES.index(p["primary_role"]) if p["primary_role"] in C.ROLES else -100
            ex.append({
                "sid": p["segment_id"], "aid": aid, "text": p["text"], "ctx": ctx, "role": role,
                "themes": [1.0 if p["theme_labels"].get(k) == "Yes" else 0.0 for k in tk],
                "feats": [1.0 if p["rhetorical_feature_labels"].get(k) == "Yes" else 0.0 for k in fk],
            })
    return ex, tk, fk


class Net(nn.Module):
    def __init__(self, name, n_th, n_ft):
        super().__init__()
        self.enc = AutoModel.from_pretrained(name, dtype=torch.float32)  # transformers 5 keeps checkpoint dtype by default
        h = self.enc.config.hidden_size
        self.drop = nn.Dropout(0.1)
        self.role = nn.Linear(h, len(C.ROLES))
        self.th = nn.Linear(h, n_th)
        self.ft = nn.Linear(h, n_ft)

    def forward(self, ids, mask):
        hs = self.enc(input_ids=ids, attention_mask=mask).last_hidden_state
        m = mask.unsqueeze(-1).float()
        pooled = self.drop((hs * m).sum(1) / m.sum(1).clamp(min=1))
        return self.role(pooled), self.th(pooled), self.ft(pooled)


def batches(ex, tok, bs, maxlen, shuffle, seed=0):
    idx = list(range(len(ex)))
    if shuffle:
        random.Random(seed).shuffle(idx)
    for s in range(0, len(idx), bs):
        b = [ex[i] for i in idx[s:s + bs]]
        enc = tok([e["text"] for e in b], [e["ctx"] for e in b], truncation="only_second",
                  max_length=maxlen, padding=True, return_tensors="pt")
        yield (enc["input_ids"], enc["attention_mask"], torch.tensor([e["role"] for e in b]),
               torch.tensor([e["themes"] for e in b]), torch.tensor([e["feats"] for e in b]))


@torch.no_grad()
def predict(net, ex, tok, bs, maxlen, dev):
    net.eval()
    R, T, F = [], [], []
    for ids, mask, *_ in batches(ex, tok, bs * 2, maxlen, False):
        r, t, f = net(ids.to(dev), mask.to(dev))
        R.append(torch.softmax(r, -1).cpu()); T.append(torch.sigmoid(t).cpu()); F.append(torch.sigmoid(f).cpu())
    return torch.cat(R).numpy(), torch.cat(T).numpy(), torch.cat(F).numpy()


def tune_thresholds(prob, y):
    th = []
    for j in range(y.shape[1]):
        best, bt = -1, 0.5
        for t in np.arange(0.1, 0.91, 0.05):
            f = f1_score(y[:, j], prob[:, j] >= t, zero_division=0)
            if f > best:
                best, bt = f, t
        th.append(float(bt))
    return np.array(th)


def score(role_p, th_p, ft_p, ex, th_t, ft_t):
    yr = np.array([e["role"] for e in ex]); keep = yr >= 0
    yt = np.array([e["themes"] for e in ex]); yf = np.array([e["feats"] for e in ex])
    return {
        "role_macro_f1": f1_score(yr[keep], role_p[keep].argmax(1), average="macro", labels=list(range(6)), zero_division=0),
        "theme_macro_f1": f1_score(yt, th_p >= th_t, average="macro", zero_division=0),
        "feature_macro_f1": f1_score(yf, ft_p >= ft_t, average="macro", zero_division=0),
    }


def run_fold(k, args, ex, tk, fk, fold_of, outdir):
    out = outdir / f"fold{k}.npz"
    if out.exists():
        print(f"fold {k} already done"); return
    torch.manual_seed(args.seed + k); random.seed(args.seed + k); np.random.seed(args.seed + k)
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    train_aids = sorted({e["aid"] for e in ex if fold_of[e["aid"]] != k})
    rng = random.Random(args.seed + k)
    val_aids = set(rng.sample(train_aids, max(1, len(train_aids) // 10)))
    tr = [e for e in ex if fold_of[e["aid"]] != k and e["aid"] not in val_aids]
    va = [e for e in ex if e["aid"] in val_aids]
    te = [e for e in ex if fold_of[e["aid"]] == k]
    tok = AutoTokenizer.from_pretrained(args.model)
    net = Net(args.model, len(tk), len(fk)).to(dev)
    # Class weights: inverse frequency (role), pos_weight capped at 10 (multi-label)
    yr = np.array([e["role"] for e in tr]); cnt = np.bincount(yr[yr >= 0], minlength=6)
    rw = torch.tensor(len(yr[yr >= 0]) / (6 * np.maximum(cnt, 1)), dtype=torch.float).to(dev)
    def pw(key):
        y = np.array([e[key] for e in tr]); pos = y.sum(0)
        return torch.tensor(np.minimum((len(y) - pos) / np.maximum(pos, 1), 10.0), dtype=torch.float).to(dev)
    ce = nn.CrossEntropyLoss(weight=rw, ignore_index=-100)
    bce_t, bce_f = nn.BCEWithLogitsLoss(pos_weight=pw("themes")), nn.BCEWithLogitsLoss(pos_weight=pw("feats"))
    opt = torch.optim.AdamW(net.parameters(), lr=args.lr, weight_decay=0.01)
    steps = args.epochs * ((len(tr) + args.batch - 1) // args.batch)
    sch = get_linear_schedule_with_warmup(opt, int(0.1 * steps), steps)
    best, best_state = -1, None
    t0 = time.time()
    for ep in range(args.epochs):
        net.train()
        for i, (ids, mask, r, t, f) in enumerate(batches(tr, tok, args.batch, args.maxlen, True, args.seed + ep)):
            lr_, lt, lf = net(ids.to(dev), mask.to(dev))
            r = r.to(dev)
            l_role = ce(lr_, r) if (r >= 0).any() else lr_.sum() * 0.0
            loss = l_role + bce_t(lt, t.to(dev)) + bce_f(lf, f.to(dev))
            if not torch.isfinite(loss):
                print(f"fold {k} ep {ep} step {i}: non-finite loss (role {l_role.item()}), batch skipped", flush=True)
                opt.zero_grad(); sch.step(); continue
            loss.backward(); nn.utils.clip_grad_norm_(net.parameters(), 1.0)
            opt.step(); sch.step(); opt.zero_grad()
            if i % 50 == 0:
                print(f"fold {k} ep {ep} step {i} loss {loss.item():.3f} {time.time() - t0:.0f}s", flush=True)
        rp, tp, fp = predict(net, va, tok, args.batch, args.maxlen, dev)
        tt = tune_thresholds(tp, np.array([e["themes"] for e in va])); ft = tune_thresholds(fp, np.array([e["feats"] for e in va]))
        s = score(rp, tp, fp, va, tt, ft); val = np.mean(list(s.values()))
        print(f"fold {k} ep {ep} val {s}", flush=True)
        if val > best:
            best = val; best_state = {kk: v.detach().cpu().clone() for kk, v in net.state_dict().items()}; best_th = (tt, ft)
    net.load_state_dict(best_state)
    rp, tp, fp = predict(net, te, tok, args.batch, args.maxlen, dev)
    np.savez(out, sid=np.array([e["sid"] for e in te]), role=rp, themes=tp, feats=fp,
             th_themes=best_th[0], th_feats=best_th[1])
    print(f"fold {k} test {score(rp, tp, fp, te, *best_th)} ({time.time() - t0:.0f}s)", flush=True)


def summarize(args, ex, tk, fk, outdir):
    sid_ix = {e["sid"]: i for i, e in enumerate(ex)}
    n = len(ex); R = np.zeros((n, 6)); T = np.zeros((n, len(tk))); F = np.zeros((n, len(fk)))
    TP = np.zeros_like(T, dtype=bool); FP = np.zeros_like(F, dtype=bool); seen = np.zeros(n, bool)
    for k in range(C.K):
        d = np.load(outdir / f"fold{k}.npz")
        ix = [sid_ix[s] for s in d["sid"]]
        R[ix] = d["role"]; T[ix] = d["themes"]; F[ix] = d["feats"]
        TP[ix] = d["themes"] >= d["th_themes"]; FP[ix] = d["feats"] >= d["th_feats"]; seen[ix] = True
    assert seen.all()
    yr = np.array([e["role"] for e in ex]); keep = yr >= 0
    yt = np.array([e["themes"] for e in ex]).astype(int); yf = np.array([e["feats"] for e in ex]).astype(int)
    pr = R.argmax(1)
    res = {
        "model": args.model, "epochs": args.epochs,
        "role_macro_f1": round(f1_score(yr[keep], pr[keep], average="macro", labels=list(range(6))), 3),
        "role_accuracy": round(float((yr[keep] == pr[keep]).mean()), 3),
        "role_macro_f1_excluding_Other": round(f1_score(yr[keep & (yr != 5)], pr[keep & (yr != 5)], average="macro", labels=list(range(5)), zero_division=0), 3),
        "role_f1_per_class": dict(zip(C.ROLE_SHORT, [round(x, 3) for x in f1_score(yr[keep], pr[keep], average=None, labels=list(range(6)))])),
        "theme_macro_f1": round(f1_score(yt, TP, average="macro"), 3), "theme_micro_f1": round(f1_score(yt, TP, average="micro"), 3),
        "theme_f1_per_label": dict(zip(tk, [round(x, 3) for x in f1_score(yt, TP, average=None)])),
        "feature_macro_f1": round(f1_score(yf, FP, average="macro"), 3),
        "feature_f1_per_label": dict(zip(fk, [round(x, 3) for x in f1_score(yf, FP, average=None)])),
        "label_status": "Agreement with AI-drafted, researcher-approved labels (not independent human gold)",
    }
    np.savez(outdir / "oof.npz", sid=np.array([e["sid"] for e in ex]), role=R, themes=T, feats=F, theme_pred=TP, feat_pred=FP)
    (outdir / "metrics.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps(res, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="microsoft/deberta-v3-xsmall")
    ap.add_argument("--epochs", type=int, default=2)
    ap.add_argument("--batch", type=int, default=16)
    ap.add_argument("--lr", type=float, default=5e-5)
    ap.add_argument("--maxlen", type=int, default=128)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--fold", default="all")
    ap.add_argument("--summarize", action="store_true")
    ap.add_argument("--threads", type=int, default=0, help="CPU threads (0 = torch default)")
    args = ap.parse_args()
    if args.threads:
        torch.set_num_threads(args.threads)
    _, paras, _, fold_of = C.load()
    ex, tk, fk = build_examples(paras)
    outdir = C.RES / "stage2" / args.model.split("/")[-1]
    outdir.mkdir(parents=True, exist_ok=True)
    if args.summarize:
        return summarize(args, ex, tk, fk, outdir)
    folds = range(C.K) if args.fold == "all" else [int(args.fold)]
    for k in folds:
        run_fold(k, args, ex, tk, fk, fold_of, outdir)
    if all((outdir / f"fold{k}.npz").exists() for k in range(C.K)):
        summarize(args, ex, tk, fk, outdir)


if __name__ == "__main__":
    main()
