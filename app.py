"""BreachMap: Streamlit app.  Run with:  streamlit run app.py

Pages
- Comparison: pick two countries, see duties, overlaps, gaps and source clauses
- Validation lab: AI labels next to hand labels, scores, mistakes
- Label pairs: blind hand-labelling tool (never shows AI output)

Everything reads saved CSV / JSON files, so no API key is needed to demo.
"""
import json
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).parent
DATA, RESULTS = ROOT / "data", ROOT / "results"
COUNTRIES = {"SG": "Singapore", "MY": "Malaysia", "IN": "India"}
THEMES = {"notify_regulator": "Notify the regulator", "notify_individuals": "Notify affected people",
          "notify_controller": "Processor tells the controller", "security_safeguards": "Security safeguards",
          "records": "Records"}
LABELS = ["Same", "Partial", "Different"]
DISCLAIMER = "Research prototype. Not legal advice. Laws change: always read the linked official source."

st.set_page_config(page_title="BreachMap", page_icon="🗺️", layout="wide")


@st.cache_data
def load_reqs():
    return pd.read_csv(DATA / "requirements.csv").fillna("")


@st.cache_data
def load_ai():
    runs = sorted(RESULTS.glob("ai_labels_run*.csv"))
    if not runs:
        return None
    ai = pd.concat([pd.read_csv(f) for f in runs])
    maj = ai.groupby("pair_id").label.agg(lambda s: s.mode()[0])
    agree = ai.groupby("pair_id").label.nunique() == 1
    reason = ai[ai.run == ai.run.min()].set_index("pair_id").reason
    pairs = pd.read_csv(DATA / "pairs.csv")
    pairs["ai"] = pairs.pair_id.map(maj)
    pairs["runs_agree"] = pairs.pair_id.map(agree)
    pairs["reason"] = pairs.pair_id.map(reason)
    return pairs


def badges(r):
    b = []
    b.append({"statute": "🟦 statute", "regulation": "🟪 regulation", "guideline": "⬜ guideline"}[r.binding])
    b.append({"yes": "🟢 in force", "not_yet": f"🟠 not yet in force (expected {r.in_force_date})",
              "partial": "🟡 partly in force"}[r.in_force])
    if r.text_status != "verbatim_checked":
        b.append("✏️ wording not yet checked against source")
    return " · ".join(b)


def duty_card(r):
    with st.container(border=True):
        st.markdown(f"**{r.plain_summary}**")
        meta = []
        if r.deadline:
            meta.append(f"⏱ {r.deadline}")
        if r.trigger:
            meta.append(f"when: {r.trigger}")
        if meta:
            st.caption(" · ".join(meta))
        st.caption(badges(r))
        with st.expander(f"Source: {r.instrument}, {r.provision}"):
            st.markdown(f"> {r.duty_text}")
            st.markdown(f"[Open official source]({r.source_url})")
            if r.notes:
                st.caption(r.notes)


def page_compare():
    st.title("Compare breach duties")
    st.info("**Scenario:** *Kopi Cloud*, a 40-person SaaS company with customers in Singapore and Malaysia, "
            "finds that a misconfigured storage bucket exposed 3,200 customer records (names, emails, NRIC numbers).")
    reqs = load_reqs()
    c1, c2 = st.columns(2)
    a = c1.selectbox("Country A", list(COUNTRIES), format_func=COUNTRIES.get, index=0)
    b = c2.selectbox("Country B", [c for c in COUNTRIES if c != a], format_func=COUNTRIES.get, index=0)
    ai = load_ai()
    if ai is None:
        st.warning("No saved AI results yet. Run `python -m pipeline.label --run 1`.")
        return
    ai = ai[ai.ai.isin(["Same", "Partial"])]
    ai = ai[((ai.req_id_a.str[:2] == a) & (ai.req_id_b.str[:2] == b)) |
            ((ai.req_id_a.str[:2] == b) & (ai.req_id_b.str[:2] == a))]
    idx = reqs.set_index("req_id")

    def matches(rid):
        m = ai[(ai.req_id_a == rid) | (ai.req_id_b == rid)]
        return [(row.req_id_b if row.req_id_a == rid else row.req_id_a, row.ai, row.reason, row.runs_agree)
                for row in m.itertuples()]

    ra, rb = reqs[reqs.country == a], reqs[reqs.country == b]
    n_overlap = len(ai)
    gaps_a = [r for r in ra.req_id if not matches(r)]
    gaps_b = [r for r in rb.req_id if not matches(r)]
    m1, m2, m3 = st.columns(3)
    m1.metric("Matched duty pairs", n_overlap)
    m2.metric(f"Only in {COUNTRIES[a]}", len(gaps_a))
    m3.metric(f"Only in {COUNTRIES[b]}", len(gaps_b))

    for theme, title in THEMES.items():
        ta, tb = ra[ra.theme == theme], rb[rb.theme == theme]
        if ta.empty and tb.empty:
            continue
        st.subheader(title)
        col_a, col_b = st.columns(2)
        for col, rows, other in ((col_a, ta, b), (col_b, tb, a)):
            col.markdown(f"#### {COUNTRIES[rows.country.iloc[0]] if len(rows) else ''}")
            for r in rows.itertuples():
                col.markdown(f"`{r.req_id}`")
                with col:
                    duty_card(r)
                    ms = matches(r.req_id)
                    if not ms:
                        st.markdown(f"🔴 **Gap:** no matching duty found in {COUNTRIES[other]}")
                    for rid, lab, reason, agree in ms:
                        icon = "🟢" if lab == "Same" else "🟡"
                        flag = "" if agree else " (AI runs disagreed)"
                        st.markdown(f"{icon} **{lab}** as `{rid}`{flag}: {reason}")
    st.caption("Matches are AI labels (majority of 3 runs). Check the Validation lab for how often they are right.")


def page_validation():
    st.title("Validation lab")
    mfile = RESULTS / "metrics.json"
    if not mfile.exists():
        st.warning("No evaluation yet. Finish hand labels, then run `python -m pipeline.evaluate`.")
        return
    m = json.loads(mfile.read_text())
    ev = pd.read_csv(RESULTS / "eval_pairs.csv")
    llm, emb, con = m["llm_majority"], m["embedding_baseline"], m["consistency"]
    c = st.columns(4)
    c[0].metric("LLM accuracy (3-way)", f"{llm['accuracy']:.0%}",
                f"{llm['accuracy'] - emb['accuracy']:+.0%} vs embeddings alone")
    c[1].metric("Cohen's kappa vs hand labels", f"{llm['cohen_kappa']:.2f}")
    c[2].metric("Match precision / recall", f"{llm['match_binary']['precision']:.0%} / {llm['match_binary']['recall']:.0%}")
    allc = m.get("consistency_all_pairs", {"pairs": llm["n"], "all_agree_share": con["all_agree_share"]})
    c[3].metric(f"Runs fully agree ({con['runs']} runs, {allc['pairs']} pairs)", f"{allc['all_agree_share']:.0%}")
    st.info(f"**Pilot check.** Scored on {m.get('scope', 'all labelled pairs')}: {llm['n']} pairs hand-labelled blind by one person. "
            f"Match / no-match agreement with the hand labels: {m.get('match_agreement', 0):.0%}. "
            "A larger, double-labelled test set is future work.")
    st.caption(f"{llm['n']} pairs, hand-labelled blind by one person. Model: {m['model']}, prompt {m['prompt_version']}. "
               f"Embeddings baseline thresholds were tuned on the same pairs, so it is an optimistic baseline.")

    left, right = st.columns(2)
    with left:
        st.subheader("Per label")
        rows = []
        for name, s in (("LLM", llm), ("Embeddings only", emb)):
            for lab in LABELS:
                pl = s["per_label"][lab]
                rows.append({"method": name, "label": lab, "precision": pl["precision"],
                             "recall": pl["recall"], "f1": pl["f1"], "support": pl["support"]})
        st.dataframe(pd.DataFrame(rows).style.format({"precision": "{:.2f}", "recall": "{:.2f}", "f1": "{:.2f}"}),
                     hide_index=True, width="stretch")
    with right:
        st.subheader("Confusion matrix (rows = hand label)")
        st.dataframe(pd.DataFrame(llm["confusion"], index=LABELS, columns=[f"AI: {l}" for l in LABELS]),
                     width="stretch")

    st.subheader("Every pair")
    show = st.radio("Show", ["Mistakes only", "All pairs", "Runs disagreed"], horizontal=True)
    view = ev if show == "All pairs" else ev[~ev.correct] if show == "Mistakes only" else ev[~ev.runs_agree]
    st.dataframe(view[["pair_id", "req_id_a", "req_id_b", "hand", "ai", "embed_pred", "cosine", "runs_agree", "ai_reason"]],
                 hide_index=True, width="stretch")

    wrong = ev[~ev.correct]
    if len(wrong):
        st.subheader("Look at one mistake")
        pid = st.selectbox("Pair", wrong.pair_id)
        w = wrong[wrong.pair_id == pid].iloc[0]
        idx = load_reqs().set_index("req_id")
        st.markdown(f"Hand label **{w.hand}**, AI said **{w.ai}**. AI reason: _{w.ai_reason}_")
        c1, c2 = st.columns(2)
        for col, rid in ((c1, w.req_id_a), (c2, w.req_id_b)):
            r = idx.loc[rid]
            col.markdown(f"`{rid}` {COUNTRIES[r.country]}")
            with col:
                duty_card(r)


def page_label():
    st.title("Label pairs (blind)")
    st.warning("Label from the duty text alone. Do not open AI results until you have finished.")
    path = DATA / "hand_labels.csv"
    lab = pd.read_csv(path, dtype=str).fillna("")
    idx = load_reqs().set_index("req_id")
    todo = lab[lab.label == ""]
    st.progress(1 - len(todo) / len(lab), text=f"{len(lab) - len(todo)} of {len(lab)} labelled")
    who = st.text_input("Your name", value=st.session_state.get("who", ""))
    st.session_state.who = who
    st.markdown("**Same**: same duty, same trigger, comparable deadline · **Partial**: same purpose, different "
                "trigger / deadline / scope / audience · **Different**: different duty")
    choice = st.selectbox("Pair", lab.pair_id, index=int(todo.index[0]) if len(todo) else 0)
    row = lab[lab.pair_id == choice].iloc[0]
    c1, c2 = st.columns(2)
    for col, rid in ((c1, row.req_id_a), (c2, row.req_id_b)):
        r = idx.loc[rid]
        with col:
            st.markdown(f"`{rid}` **{COUNTRIES[r.country]}**, {r.instrument} {r.provision}")
            st.markdown(f"> {r.duty_text}")
            st.caption(f"Trigger: {r.trigger or '-'} · Deadline: {r.deadline or '-'} · Holder: {r.duty_holder}")
    current = row.label if row.label in LABELS else None
    label = st.radio("Label", LABELS, index=LABELS.index(current) if current else None, horizontal=True)
    note = st.text_input("Note (optional)", value=row.note)
    if st.button("Save", type="primary", disabled=not (label and who)):
        lab.loc[lab.pair_id == choice, ["label", "labeller", "note"]] = [label, who, note]
        lab.to_csv(path, index=False)
        st.success(f"Saved {choice}")
        st.rerun()


st.sidebar.title("🗺️ BreachMap")
page = st.sidebar.radio("View", ["Comparison", "Validation lab", "Label pairs"])
st.sidebar.caption(DISCLAIMER)
st.sidebar.caption("Countries: Singapore, Malaysia, India. Breach duties only.")
{"Comparison": page_compare, "Validation lab": page_validation, "Label pairs": page_label}[page]()
