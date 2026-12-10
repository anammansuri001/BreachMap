# BreachMap: 5-day plan (10 to 15 Dec 2026)

Scope: Singapore, Malaysia, India. Breach duties only. Demo runs on saved results.
Stack: Python, Streamlit, CSV, sentence-transformers, one LLM API, pandas, scikit-learn.

## Days
| Day | Date | Goal | Done when |
|---|---|---|---|
| 1 | Thu 10 Dec | Schema locked, ~10 duties per country collected from official sources | requirements.csv has ~30 rows, every row has an official URL |
| 2 | Fri 11 Dec | Pipeline: embeddings shortlist + LLM labels Same/Partial/Different with reason. Pair list frozen. | pairs.csv exists; Anam hand-labels it BEFORE any AI run is looked at |
| 3 | Sat 12 Dec | End to end: LLM run x3 (consistency), results saved, Streamlit comparison view | `streamlit run app.py` shows SG vs MY with source clauses |
| 4 | Sun 13 Dec | Validation lab: accuracy, precision/recall per label, run agreement, embeddings-only baseline, 2-3 error write-ups. Citation check. | Validation view + eval report numbers |
| 5 | Mon 14 Dec | README, demo script, rehearse, buffer. 15 Dec = deadline. | Repo/zip ready, demo rehearsed |

Go-to-market kit only if day 5 has time left.

## Rules
- Hand labels are made by a human without seeing AI output. Freeze pairs.csv first, label in a copy, then run the AI.
- Every duty row links to an official source (statute site, regulator, government gazette). No law-firm blogs as citations.
- Record in-force status honestly (e.g. India's DPDP Rules breach rule is notified but not yet in force as of Dec 2026).
- Labelled "research prototype, not legal advice" on every screen.

## Files
```
breachmap/
  data/requirements.csv      # the duty library (schema in SCHEMA.md)
  data/pairs.csv             # candidate pairs from embedding shortlist
  data/hand_labels.csv       # human labels (made blind)
  data/ai_labels_run{1,2,3}.csv
  pipeline/shortlist.py      # embeddings -> top-k cross-country pairs
  pipeline/label.py          # LLM -> Same/Partial/Different + reason
  pipeline/evaluate.py       # metrics vs hand labels, baseline, consistency
  app.py                     # Streamlit: Comparison + Validation lab
  README.md
```
