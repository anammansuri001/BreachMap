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
_Filled in after evaluation._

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
