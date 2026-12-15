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

## Run the app (no API key needed)
```bash
pip install -r requirements.txt
python -m streamlit run app.py
```
The app reads saved results in `results/`. Pages: **Breach response** (enter your situation, get a dated checklist of who to notify, with official sources), **Compare laws**, **Validation** and **Method**. The labelling tool is linked in the footer.

## Deploy on Streamlit Community Cloud
1. Sign in at https://share.streamlit.io with GitHub and allow access to this repo.
2. Click **Create app**, then choose this repo, branch `main` and main file `app.py`. Deploy.
3. No secrets are needed. The repo is private, so the app is private at first: use **Share** to invite viewers by email, or make it public in **Settings > Sharing**.

## Re-run the pipeline
```bash
pip install -r requirements-pipeline.txt
cp .env.example .env              # add a free Gemini key from https://aistudio.google.com/apikey
python -m pipeline.shortlist      # embeddings -> data/pairs.csv (+ blank data/hand_labels.csv)
#   hand-label pairs BEFORE looking at AI output:  streamlit run app.py  -> "Label pairs"
python -m pipeline.label --run 1  # LLM labels -> results/ai_labels_run1.csv
python -m pipeline.label --run 2
python -m pipeline.label --run 3
python -m pipeline.evaluate --labels data/hand_labels_pilot2.csv --name pilot2   # -> results/metrics_pilot2.json
```
Every LLM answer is cached in `results/llm_cache.jsonl`, so re-runs cost nothing. The LLM call sits behind `pipeline/llm.py`; set `LLM_PROVIDER` to swap providers.

## Method
1. **Collect.** Duties were taken from statutes, regulations and regulator guidelines only (links in the CSV). Rows marked `text_status=draft` still need their wording checked word for word against the source.
2. **Shortlist.** Each duty is embedded (`gemini-embedding-001`; `all-MiniLM-L6-v2` via `EMBED_BACKEND=sbert`). For every duty we keep the most similar duty in each other country, plus 20 random cross-country pairs so the *Different* label is tested. This gave 64 pairs.
3. **Hand labels.** One person labelled pairs from the legal text only. Pilot 1 (P001 to P012) was a trial run. Pilot 2 is 13 randomly drawn pairs labelled in the app's Label pairs page, which never shows AI output.
4. **LLM labels.** `gemini-3.5-flash-lite` (free tier; Flash allows only 20 requests a day), temperature 0, prompt in `pipeline/label.py`, three runs.
5. **Evaluate.** Majority vote of the three runs against hand labels. The embeddings-only baseline uses cosine thresholds tuned on the same pairs, so it is optimistic.

## Results

### Pilot 2 (main result)
13 pairs drawn at random (seed 20261215) from the 52 pairs outside Pilot 1: P017, P020, P021, P027, P030, P034, P035, P044, P045, P046, P047, P053, P058. Selection did not use AI labels, similarity scores or any other information. Labels go in `data/hand_labels_pilot2.csv`, scored with `python -m pipeline.evaluate --labels data/hand_labels_pilot2.csv --name pilot2`.

| Pilot 2, 13 pairs | LLM (majority of 3 runs) | Embeddings only |
|---|---|---|
| Exact label agreement (Same / Partial / Different) | 10 of 13 (77%) | 11 of 13 (85%) |
| Match vs no-match agreement | 12 of 13 (92%) | 11 of 13 (85%) |
| "Is a match" precision / recall | 75% / 100% | 100% / 33% |
| Cohen's kappa | 0.47 | 0.46 |

- **Consistency:** all 3 runs gave the same label on all 13 pairs.
- **Label mix:** the human labelled 10 pairs Different, 2 Same and 1 Partial, so most of the set tests whether the AI can recognise unrelated duties. It labelled all 10 of those Different except one.
- **The 3 disagreements are about degree, not direction:**
  - P027: Singapore s 26C(3)(a) against the Malaysian guideline para 12. Human said Partial, AI said Same. Singapore puts the duty on the processor by statute, while Malaysia puts it in the controller's contract.
  - P053: Malaysia s 12B(1) against India r 7(2)(a). Human said Same, AI said Partial, because the triggers differ ("reason to believe" vs "becoming aware").
  - P044: Singapore's exception in s 26D(5) against Malaysia s 12B(2). Human said Different, AI said Partial.
- **Unseen subset:** on the 9 pairs that were never shown with AI labels, the LLM agreed with the human on all 9. All 9 were labelled Different, though, so this subset only tests whether the AI rejects unrelated duties.
- **Against the baseline:** embeddings alone score slightly higher on exact labels, but find only 1 of the 3 real matches. The LLM finds all 3, at the cost of one extra match the human did not see. Its thresholds were tuned on these same pairs, so the baseline is optimistic.
- 13 pairs from one labeller is a pilot, not a benchmark. Numbers in `results/metrics_pilot2.json` and `results/metrics_pilot2_unseen.json`.

**Caveat:** before labelling Pilot 2, the labeller had been sent a list of AI labels that included 4 of these 13 pairs (P027, P044, P047, P053). Results are reported for all 13 pairs and for the 9 pairs that were never shown (`data/hand_labels_pilot2_unseen.csv`, the same labels with those 4 rows removed).

### Pilot 1 (trial run)
The first hand-labelled reference was a **pilot set of 12 pairs (P001 to P012)**, labelled blind by one person before any AI output was seen. The other 52 pairs were labelled in a rushed pass and are excluded from scoring, because they are not a reliable reference. Run with `python -m pipeline.evaluate --pairs P001-P012 --name pilot1`. Full numbers in `results/metrics_pilot1.json`, and every disagreement in [`results/disagreements.md`](results/disagreements.md).

| Pilot set, 12 pairs | LLM (majority of 3 runs) | Embeddings only |
|---|---|---|
| Exact label agreement (Same / Partial / Different) | 3 of 12 (25%) | 9 of 12 (75%) |
| Match vs no-match agreement | 7 of 12 (58%) | 10 of 12 (83%) |
| "Is a match" precision / recall | 83% / 56% | 89% / 89% |
| Cohen's kappa | -0.09 | 0.43 |

**Consistency:** all 3 LLM runs gave the same label on **97% of all 64 pairs** (62 of 64), and on 11 of the 12 pilot pairs. Consistency doesn't need hand labels, so it uses the full set.

**What the disagreements show (9 of 12):**
- **Same vs Partial (4 pairs).** These are judgement calls where the law is open to interpretation. Example: P008 pairs Singapore's duty to *assess* a suspected breach (PDPA s 26C(2)) with Malaysia's duty to *notify* the Commissioner (s 12B(1)). Both start when there is "reason to believe" a breach happened, but they ask for different actions, so the AI said Partial and the labeller said Same. P006, P007 and P009 are similar.
- **AI says the duties are different (4 pairs).** P002, P010, P011 and P012 pair duties from different themes, such as security safeguards against notifying individuals. The AI labelled them Different and the labeller labelled them Same. The labeller read them as parts of one breach-response process, while the AI compared the literal duty.
- **P005.** Singapore s 24 and India s 8(5) are both general security duties. The AI said Same and the labeller said Different. India's duty is not yet in force.

**What this means:** the LLM is very consistent, but on this small pilot it is stricter than the human labeller and it often doesn't agree with them. The embeddings baseline scores higher here, but its thresholds were tuned on the same 12 pairs, so that score is optimistic. Twelve pairs from one labeller are too few to say which method is better. The next step is a properly sized test set labelled by two people, with a written labelling guide (see Limits).

## Limits
- Only breach-related duties, three countries, 30 duties, 64 pairs.
- Pilot validation only: two small pilots (12 and 13 pairs) from one labeller. No second labeller, so no inter-annotator agreement. Future work: 100+ pairs, two labellers, a shared labelling guide.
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
