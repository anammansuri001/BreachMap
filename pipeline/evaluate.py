"""Step 3: compare AI labels with blind hand labels.

    python -m pipeline.evaluate                    # all labelled pairs
    python -m pipeline.evaluate --pairs P001-P012 --name pilot1
    python -m pipeline.evaluate --labels data/hand_labels_pilot2.csv --name pilot2

Reads data/hand_labels.csv and results/ai_labels_run*.csv.
Writes results/metrics.json and results/eval_pairs.csv (used by the app).

Metrics
- 3-way accuracy, Cohen's kappa, per-label precision / recall / F1, confusion matrix
- Binary "is a match" (Same or Partial vs Different): precision, recall, F1
- Consistency across runs: share of pairs where every run gave the same label, Fleiss' kappa
- Baseline: embeddings alone, cosine thresholds picked to maximise accuracy on this
  same set (so the baseline is optimistic, which makes the comparison fair to it)
"""
import argparse
import json

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import (accuracy_score, cohen_kappa_score, confusion_matrix,
                             precision_recall_fscore_support)

from .common import DATA, LABELS, RESULTS


def fleiss_kappa(table: np.ndarray) -> float:
    n = table.sum(axis=1)[0]
    p_j = table.sum(axis=0) / table.sum()
    P_i = ((table ** 2).sum(axis=1) - n) / (n * (n - 1))
    P_bar, P_e = P_i.mean(), (p_j ** 2).sum()
    return float((P_bar - P_e) / (1 - P_e)) if P_e < 1 else 1.0


def scores(y_true, y_pred):
    p, r, f, s = precision_recall_fscore_support(y_true, y_pred, labels=LABELS, average=None, zero_division=0)
    bt = [y != "Different" for y in y_true]
    bp = [y != "Different" for y in y_pred]
    bp_, br_, bf_, _ = precision_recall_fscore_support(bt, bp, average="binary", zero_division=0)
    return {
        "n": len(y_true),
        "accuracy": accuracy_score(y_true, y_pred),
        "cohen_kappa": cohen_kappa_score(y_true, y_pred, labels=LABELS),
        "per_label": {l: {"precision": p[i], "recall": r[i], "f1": f[i], "support": int(s[i])}
                      for i, l in enumerate(LABELS)},
        "macro_f1": float(np.mean(f)),
        "match_binary": {"precision": bp_, "recall": br_, "f1": bf_},
        "confusion": confusion_matrix(y_true, y_pred, labels=LABELS).tolist(),
    }


def embedding_baseline(cos, y_true):
    best = (-1, None)
    grid = np.unique(np.round(cos, 3))
    for lo in grid:
        for hi in grid[grid >= lo]:
            pred = np.where(cos >= hi, "Same", np.where(cos >= lo, "Partial", "Different"))
            acc = accuracy_score(y_true, pred)
            if acc > best[0]:
                best = (acc, (float(lo), float(hi)), pred)
    return best[2], best[1]


def main(pair_range=None, labels_file=None, name=None):
    pairs = pd.read_csv(DATA / "pairs.csv")
    hand = pd.read_csv(labels_file or DATA / "hand_labels.csv")
    hand = hand[hand.label.isin(LABELS)]
    scope = f"all labelled pairs in {Path(labels_file).name if labels_file else 'hand_labels.csv'}"
    if pair_range:
        lo, hi = pair_range.split("-")
        hand = hand[(hand.pair_id >= lo) & (hand.pair_id <= hi)]
        scope = f"pairs {lo} to {hi}"
    runs = sorted(RESULTS.glob("ai_labels_run*.csv"))
    if hand.empty or not runs:
        raise SystemExit("Need hand labels and at least one AI run.")
    ai = pd.concat([pd.read_csv(f) for f in runs])
    wide = ai.pivot_table(index="pair_id", columns="run", values="label", aggfunc="first")
    wide.columns = [f"run{c}" for c in wide.columns]
    reasons = ai[ai.run == ai.run.min()].set_index("pair_id")["reason"]

    df = pairs.merge(hand[["pair_id", "label"]].rename(columns={"label": "hand"}), on="pair_id")
    df = df.merge(wide, left_on="pair_id", right_index=True, how="left")
    run_cols = [c for c in df.columns if c.startswith("run")]
    df["ai"] = df[run_cols].mode(axis=1)[0]            # majority vote across runs
    df["ai_reason"] = df.pair_id.map(reasons)
    df["runs_agree"] = df[run_cols].nunique(axis=1) == 1
    df["embed_pred"], thresholds = embedding_baseline(df.cosine.values, df.hand.values)
    df["correct"] = df.ai == df.hand

    table = np.array([[(df.loc[i, run_cols] == l).sum() for l in LABELS] for i in df.index])
    metrics = {
        "llm_majority": scores(df.hand, df.ai),
        "llm_per_run": {c: scores(df.hand, df[c].fillna("PARSE_ERROR"))["accuracy"] for c in run_cols},
        "embedding_baseline": {**scores(df.hand, df.embed_pred), "thresholds": thresholds},
        "consistency": {"runs": len(run_cols), "all_agree_share": float(df.runs_agree.mean()),
                        "fleiss_kappa": fleiss_kappa(table) if len(run_cols) > 1 else None},
        "consistency_all_pairs": {"pairs": int(wide.shape[0]),
                                  "all_agree_share": float((wide.nunique(axis=1) == 1).mean())},
        "match_agreement": float(((df.hand != "Different") == (df.ai != "Different")).mean()),
        "hand_label_counts": df.hand.value_counts().to_dict(),
        "scope": scope,
        "name": name or "default",
        "model": ai.model.iloc[0], "prompt_version": ai.prompt_version.iloc[0],
    }
    RESULTS.mkdir(exist_ok=True)
    suffix = f"_{name}" if name else ""
    (RESULTS / f"metrics{suffix}.json").write_text(json.dumps(metrics, indent=2, default=float))
    df.to_csv(RESULTS / f"eval_pairs{suffix}.csv", index=False)
    m = metrics["llm_majority"]
    print(f"LLM accuracy {m['accuracy']:.2f}, kappa {m['cohen_kappa']:.2f}; "
          f"embeddings-only accuracy {metrics['embedding_baseline']['accuracy']:.2f}; "
          f"runs agree on {metrics['consistency']['all_agree_share']:.0%} of pairs")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--pairs", help="range of pair ids to score, e.g. P001-P012")
    ap.add_argument("--labels", help="hand label file (default data/hand_labels.csv)")
    ap.add_argument("--name", help="save as results/metrics_<name>.json")
    a = ap.parse_args()
    main(a.pairs, a.labels, a.name)
