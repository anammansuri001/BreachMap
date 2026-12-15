# BreachMap

**How accurately and consistently can AI match data breach duties across different countries' laws?**

BreachMap is a research prototype for the veNTUre RegXperience application. It collects the legal duties a small company has after a data breach in **Singapore, Malaysia and India**, uses AI to find which duties overlap, and shows the result in a Streamlit app, together with a validation lab that measures how often the AI is right.

> Research prototype, not legal advice or a certified compliance product. Breach-related duties only. Laws change: always read the linked official source.

## What it does
- **Requirement library** (`data/requirements.csv`): 30 duties with exact text, plain summary, deadline, trigger, binding level, in-force status and an official source link. Columns are described in [SCHEMA.md](SCHEMA.md).
- **Categorisation**: notify the regulator, notify affected people, processor tells the controller, security safeguards, records.
- **AI matching**: embeddings shortlist similar cross-country duties, then one LLM (Gemini) labels each pair **Same / Partial / Different** with a reason. Three runs measure consistency.
- **Country comparison**: pick two countries, see overlaps, gaps and source clauses.
- **Validation lab**: AI labels next to blind hand labels, accuracy, Cohen's kappa, precision/recall per label, run-to-run agreement, an embeddings-only baseline, and every mistake.

## Run the demo (no API key needed)
```bash
pip install -r requirements.txt
streamlit run app.py
```
The app reads saved results in `results/`.

## Re-run the pipeline
```bash
cp .env.example .env              # add a free Gemini key from https://aistudio.google.com/apikey
python -m pipeline.shortlist      # embeddings -> data/pairs.csv (+ blank data/hand_labels.csv)
#   hand-label pairs BEFORE looking at AI output:  streamlit run app.py  -> "Label pairs"
python -m pipeline.label --run 1  # LLM labels -> results/ai_labels_run1.csv
python -m pipeline.label --run 2
python -m pipeline.label --run 3
python -m pipeline.evaluate       # -> results/metrics.json, results/eval_pairs.csv
```
Every LLM answer is cached in `results/llm_cache.jsonl`, so re-runs cost nothing. The LLM call sits behind `pipeline/llm.py`; set `LLM_PROVIDER` to swap providers.

## Method
1. **Collect.** Duties were taken from statutes, regulations and regulator guidelines only (links in the CSV). Rows marked `text_status=draft` still need their wording checked word for word against the source.
2. **Shortlist.** Each duty is embedded (`gemini-embedding-001`; `all-MiniLM-L6-v2` via `EMBED_BACKEND=sbert`). For every duty we keep the most similar duty in each other country, plus 20 random cross-country pairs so the *Different* label is tested. This gave 64 pairs.
3. **Hand labels.** One person labelled all pairs blind, from the legal text only, before seeing any AI output.
4. **LLM labels.** `gemini-3.5-flash-lite` (free tier; Flash allows only 20 requests a day), temperature 0, prompt in `pipeline/label.py`, three runs.
5. **Evaluate.** Majority vote of the three runs against hand labels. The embeddings-only baseline uses cosine thresholds tuned on the same pairs, so it is optimistic.

## Results
64 pairs, hand-labelled blind by one person (Anam), compared with the majority vote of 3 Gemini 3.5 Flash-Lite runs. Full numbers in `results/metrics.json`; every disagreement in [`results/disagreements.md`](results/disagreements.md).

| | LLM (majority of 3 runs) | Embeddings only |
|---|---|---|
| 3-way accuracy | 41% | 84% |
| Cohen's kappa vs hand labels | -0.01 | -0.03 |
| Macro F1 | 0.24 | 0.31 |
| "Is a match" precision / recall | 14% / 56% | 0% / 0% |

- **Hand labels are very unbalanced:** 55 Different, 8 Same, 1 Partial. The embeddings baseline reaches 84% only by calling almost every pair Different, which is why its kappa is about zero. Accuracy alone is misleading on this set.
- **The LLM and the hand labels mostly disagree on Partial.** The LLM called 28 pairs Partial, almost all of them duties on the same theme (for example Singapore's 3-day PDPC deadline against Malaysia's 72-hour Commissioner deadline), while the hand labels called those Different.
- **Consistency is high:** all 3 runs gave the same label on 97% of pairs (Fleiss' kappa 0.96). Per-run accuracy: 41%, 39%, 41%.
- **Caution:** all 9 non-Different hand labels fall in the first 12 pairs (P001 to P012), and pairs P013 to P064 are all labelled Different, including pairs on the same theme. This pattern is being re-checked. If labels are revised, the blind first pass stays in git history (commit 269b792) and both passes will be reported.

## Limits
- Only breach-related duties, three countries, 30 duties, 64 pairs.
- One person's labels; no second labeller, so no inter-annotator agreement.
- India's DPDP Act s 8 and DPDP Rules 2025 are notified but **not yet in force** (expected May 2027).
- Malaysia's 72-hour and 7-day deadlines come from a Commissioner guideline, not the Act itself.
- Laws and guidance change; the dataset records the date each source was checked.

## Repository
```
data/requirements.csv   duty library        pipeline/shortlist.py  embeddings + pair list
data/pairs.csv          frozen pair list    pipeline/label.py      LLM labelling
data/hand_labels.csv    blind human labels  pipeline/evaluate.py   metrics
results/                saved AI output     app.py                 Streamlit app
```
