"""Step 1: embed every duty, then build the candidate pair list.

For each duty, take the top-k most similar duties from each OTHER country,
plus a few random low-similarity pairs so the 'Different' label gets tested.
Writes data/pairs.csv. Freeze this file before anyone looks at AI labels.

    python -m pipeline.shortlist --k 3 --random 15

Embedding backend (EMBED_BACKEND in .env):
  sbert  (default) sentence-transformers all-MiniLM-L6-v2, runs locally
  gemini gemini-embedding-001 through the Gemini API (used for the saved results)
"""
import argparse
import os
import itertools
import random

import numpy as np
import pandas as pd
from dotenv import load_dotenv

from .common import DATA, load_requirements, req_text

load_dotenv()
SBERT_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
GEMINI_EMBED = "gemini-embedding-001"


def embed(texts):
    backend = os.getenv("EMBED_BACKEND", "sbert")
    if backend == "gemini":
        from google import genai
        client = genai.Client()
        r = client.models.embed_content(model=GEMINI_EMBED, contents=texts)
        emb = np.array([e.values for e in r.embeddings])
        name = GEMINI_EMBED
    else:
        from sentence_transformers import SentenceTransformer
        emb = SentenceTransformer(SBERT_MODEL).encode(texts)
        name = SBERT_MODEL
    emb = emb / np.linalg.norm(emb, axis=1, keepdims=True)
    return emb, name


def main(k: int, n_random: int, seed: int):
    df = load_requirements().reset_index(drop=True)
    emb, name = embed([req_text(r) for _, r in df.iterrows()])
    print(f"Embedded {len(df)} duties with {name}")
    sim = emb @ emb.T
    np.save(DATA / "embeddings.npy", emb)

    chosen = {}
    for i, a in df.iterrows():
        for country in df.country.unique():
            if country == a.country:
                continue
            idx = df.index[df.country == country]
            top = sorted(idx, key=lambda j: -sim[i, j])[:k]
            for j in top:
                key = tuple(sorted((i, j)))
                chosen[key] = True

    rng = random.Random(seed)
    cross = [p for p in itertools.combinations(df.index, 2)
             if df.country[p[0]] != df.country[p[1]] and p not in chosen]
    for p in rng.sample(cross, min(n_random, len(cross))):
        chosen[p] = False

    rows = []
    for n, ((i, j), in_short) in enumerate(sorted(chosen.items()), 1):
        rows.append({"pair_id": f"P{n:03d}", "req_id_a": df.req_id[i], "req_id_b": df.req_id[j],
                     "cosine": round(float(sim[i, j]), 4), "in_shortlist": in_short,
                     "embed_model": name})
    out = pd.DataFrame(rows)
    out.to_csv(DATA / "pairs.csv", index=False)
    # Blank labelling sheet with no AI output on it.
    sheet = out[["pair_id", "req_id_a", "req_id_b"]].copy()
    sheet["label"] = ""
    sheet["labeller"] = ""
    sheet["note"] = ""
    target = DATA / "hand_labels.csv"
    if not target.exists():
        sheet.to_csv(target, index=False)
    print(f"{len(out)} pairs written ({out.in_shortlist.sum()} shortlisted, {(~out.in_shortlist).sum()} random)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--random", type=int, default=15)
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    main(a.k, a.random, a.seed)
