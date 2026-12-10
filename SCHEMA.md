# Data schema

## data/requirements.csv (one row per duty)
| column | type | example | notes |
|---|---|---|---|
| req_id | str | SG-NOT-01 | `{COUNTRY}-{THEME}-{nn}`, never reused |
| country | enum | SG / MY / IN | |
| instrument | str | Personal Data Protection Act 2012 | law, regulation or official guideline |
| provision | str | s 26D(1) | section / rule / paragraph |
| theme | enum | notify_regulator / notify_individuals / notify_controller / security_safeguards / records | the spec's four categories, plus notify_controller for processor-to-controller duties |
| duty_text | str | (verbatim quote) | exact wording from the source, no paraphrase |
| plain_summary | str | Tell the PDPC within 3 calendar days after deciding the breach is notifiable. | one sentence, plain English |
| deadline | str | 3 calendar days | blank if none |
| trigger | str | significant harm or ≥500 individuals | when the duty applies |
| duty_holder | str | organisation | organisation / data fiduciary / data controller / data processor |
| binding | enum | statute / regulation / guideline | guidelines are weaker; show this in the app |
| in_force | enum | yes / not_yet / partial | |
| in_force_date | date | 2021-02-01 | ISO date, best known |
| source_url | url | https://sso.agc.gov.sg/Act/PDPA2012 | official source only |
| text_status | enum | draft / verbatim_checked | `draft` until a human has pasted the exact wording from source_url |
| source_checked_on | date | 2026-12-10 | date a human last opened the link and confirmed the text |
| notes | str | | anything odd |

## data/pairs.csv (frozen before any LLM run)
| column | notes |
|---|---|
| pair_id | P001... |
| req_id_a, req_id_b | always different countries |
| cosine | embedding similarity |
| in_shortlist | true if top-k by embeddings; add some random low-similarity pairs too so "Different" is tested |

## data/hand_labels.csv
| pair_id | label (Same / Partial / Different) | labeller | note |

Label guide: **Same** = same duty, same trigger, deadline within the same order of magnitude. **Partial** = same purpose but different trigger, deadline, scope or audience. **Different** = different duty.

## data/ai_labels_run{n}.csv
| pair_id | label | reason | model | prompt_version | run | timestamp |
