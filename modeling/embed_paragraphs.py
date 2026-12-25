"""Encode every paragraph once with a frozen sentence-embedding model (shared by Stages 3-6, 8).

Default model: sentence-transformers/all-MiniLM-L12-v2 (384-d, runs on CPU in a few minutes).
Output: modeling/results/embeddings/<model>.npz with segment ids and L2-normalised vectors.
"""
import argparse
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="sentence-transformers/all-MiniLM-L12-v2")
    args = ap.parse_args()
    from sentence_transformers import SentenceTransformer
    _, paras, _, _ = C.load()
    m = SentenceTransformer(args.model)
    E = m.encode([p["text"] for p in paras], batch_size=64, normalize_embeddings=True, show_progress_bar=False)
    out = C.RES / "embeddings"; out.mkdir(parents=True, exist_ok=True)
    np.savez(out / (args.model.split("/")[-1] + ".npz"), sid=np.array([p["segment_id"] for p in paras]), E=E.astype(np.float32))
    print("saved", E.shape)


if __name__ == "__main__":
    main()
