"""Step 2: ask one LLM to label each pair Same / Partial / Different with a reason.

Run it several times to measure consistency:
    python -m pipeline.label --run 1
    python -m pipeline.label --run 2
    python -m pipeline.label --run 3
Writes results/ai_labels_run{n}.csv. Do NOT open these until hand labels are done.
"""
import argparse
import json
from datetime import datetime, timezone

import pandas as pd
from .common import DATA, LABELS, RESULTS, load_requirements
from .llm import ask, provider_model

PROMPT_VERSION = "v1"
SYSTEM = (
    "You compare two legal duties about personal data breaches from different countries. "
    "Answer with JSON only: {\"label\": \"Same\"|\"Partial\"|\"Different\", \"reason\": \"<one or two sentences>\"}.\n"
    "Same = the same duty with the same trigger and a comparable deadline.\n"
    "Partial = the same purpose but a different trigger, deadline, scope or audience.\n"
    "Different = a different duty."
)


def describe(r) -> str:
    return (f"Country: {r.country}\nSource: {r.instrument} {r.provision}\nTheme: {r.theme}\n"
            f"Trigger: {r.trigger}\nDeadline: {r.deadline}\nText: {r.duty_text}")


def parse(text: str) -> dict:
    start, end = text.find("{"), text.rfind("}")
    try:
        d = json.loads(text[start:end + 1])
        if d.get("label") in LABELS:
            return d
    except Exception:
        pass
    return {"label": "PARSE_ERROR", "reason": text[:300]}


def main(run: int):
    reqs = load_requirements().set_index("req_id")
    pairs = pd.read_csv(DATA / "pairs.csv")
    out = []
    for p in pairs.itertuples():
        a, b = reqs.loc[p.req_id_a], reqs.loc[p.req_id_b]
        user = f"Duty A\n{describe(a)}\n\nDuty B\n{describe(b)}"
        d = parse(ask(SYSTEM, user, run=run))
        out.append({"pair_id": p.pair_id, "label": d["label"], "reason": d.get("reason", ""),
                    "model": provider_model()[1], "prompt_version": PROMPT_VERSION,
                    "run": run, "timestamp": datetime.now(timezone.utc).isoformat()})
        print(p.pair_id, d["label"])
    RESULTS.mkdir(exist_ok=True)
    pd.DataFrame(out).to_csv(RESULTS / f"ai_labels_run{run}.csv", index=False)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", type=int, required=True)
    main(ap.parse_args().run)
