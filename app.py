"""BreachMap: Streamlit app.  Run with:  streamlit run app.py

Pages
- Comparison: pick two countries, see duties, overlaps, gaps and source clauses
- Validation lab: AI labels next to hand labels, scores, mistakes
- Label pairs: blind hand-labelling tool (never shows AI output)

Everything reads saved CSV / JSON files, so no API key is needed to demo.
"""
import html
import json
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).parent
DATA, RESULTS = ROOT / "data", ROOT / "results"
COUNTRIES = {"SG": "Singapore", "MY": "Malaysia", "IN": "India"}
FLAGS = {"SG": "🇸🇬", "MY": "🇲🇾", "IN": "🇮🇳"}
REGULATOR = {"SG": "PDPC", "MY": "PDP Commissioner", "IN": "Data Protection Board"}
THEMES = {"notify_regulator": ("📣", "Notify the regulator"),
          "notify_individuals": ("👥", "Notify affected people"),
          "notify_controller": ("🔗", "Processor tells the controller"),
          "security_safeguards": ("🛡️", "Security safeguards"),
          "records": ("🗂️", "Records")}
LABELS = ["Same", "Partial", "Different"]
LABEL_FILES = {"Pilot 2 (13 pairs)": "hand_labels_pilot2.csv", "Pilot 1 / full list (64 pairs)": "hand_labels.csv"}
DISCLAIMER = "Research prototype. Not legal advice. Laws change: always read the linked official source."

st.set_page_config(page_title="BreachMap", page_icon="🗺️", layout="wide")
st.markdown("""
<style>
.block-container {padding-top: 2rem; max-width: 1250px;}
.bm-hero {background: linear-gradient(135deg, #0f2a4a 0%, #1d4f7a 100%); color: #fff;
          padding: 1.4rem 1.6rem; border-radius: 14px; margin-bottom: 1.2rem;}
.bm-hero h1 {color: #fff; margin: 0 0 .3rem 0; font-size: 1.9rem;}
.bm-hero p {margin: 0; opacity: .9;}
.bm-scn {background: #fff8e6; border-left: 4px solid #f0a500; padding: .8rem 1rem;
         border-radius: 8px; margin-bottom: 1rem; color: #3b2f00;}
.bm-card {border: 1px solid #e3e8ef; border-radius: 12px; padding: .85rem 1rem; margin-bottom: .6rem;
          background: #fff; box-shadow: 0 1px 2px rgba(16,24,40,.04);}
.bm-card .sum {font-weight: 600; color: #101828; margin-bottom: .35rem;}
.bm-card .meta {font-size: .82rem; color: #475467; margin-bottom: .35rem;}
.bm-id {font-family: monospace; font-size: .75rem; color: #667085;}
.pill {display: inline-block; padding: .1rem .55rem; border-radius: 999px; font-size: .74rem;
       font-weight: 600; margin: 0 .25rem .25rem 0;}
.p-statute {background: #e0ecff; color: #1849a9;} .p-regulation {background: #efe5ff; color: #5925dc;}
.p-guideline {background: #f2f4f7; color: #344054;} .p-yes {background: #dcfae6; color: #067647;}
.p-not_yet {background: #fef0c7; color: #93370d;} .p-partial {background: #fef0c7; color: #93370d;}
.p-draft {background: #f2f4f7; color: #667085;}
.m {font-size: .84rem; padding: .35rem .6rem; border-radius: 8px; margin-top: .35rem;}
.m-Same {background: #ecfdf3; color: #05603a;} .m-Partial {background: #fffaeb; color: #93370d;}
.m-gap {background: #fef3f2; color: #b42318;}
.theme-h {font-size: 1.15rem; font-weight: 700; margin: 1.3rem 0 .5rem 0; padding-bottom: .3rem;
          border-bottom: 2px solid #e3e8ef;}
</style>
""", unsafe_allow_html=True)


def esc(x):
    return html.escape(str(x))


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


def pills(r):
    out = [f'<span class="pill p-{r.binding}">{esc(r.binding)}</span>']
    status = {"yes": "in force", "not_yet": f"not yet in force · expected {r.in_force_date}",
              "partial": "partly in force"}[r.in_force]
    out.append(f'<span class="pill p-{r.in_force}">{esc(status)}</span>')
    if r.text_status != "verbatim_checked":
        out.append('<span class="pill p-draft">wording to verify</span>')
    return "".join(out)


def duty_card(r, rid, extra_html=""):
    meta = []
    if r.deadline:
        meta.append(f"⏱ <b>{esc(r.deadline)}</b>")
    if r.trigger:
        meta.append(f"when: {esc(r.trigger)}")
    st.markdown(f"""<div class="bm-card"><div class="bm-id">{esc(rid)} · {esc(r.instrument)}, {esc(r.provision)}</div>
<div class="sum">{esc(r.plain_summary)}</div><div class="meta">{' · '.join(meta)}</div>{pills(r)}{extra_html}</div>""",
                unsafe_allow_html=True)
    with st.expander("Source clause"):
        st.markdown(f"> {r.duty_text}")
        st.markdown(f"[Open official source ↗]({r.source_url})")
        if r.notes:
            st.caption(r.notes)


def page_compare():
    st.markdown("""<div class="bm-hero"><h1>🗺️ BreachMap</h1>
<p>What a small company must do after a data breach, compared across Singapore, Malaysia and India.</p></div>""",
                unsafe_allow_html=True)
    st.markdown("""<div class="bm-scn"><b>Scenario: Kopi Cloud</b>, a 40-person SaaS company, finds that a misconfigured
storage bucket exposed 3,200 customer records (names, emails, ID numbers). It has customers in two countries.
What does it have to do, and where do the rules differ?</div>""", unsafe_allow_html=True)
    reqs = load_reqs()
    c1, c2, _ = st.columns([1, 1, 2])
    a = c1.selectbox("Country A", list(COUNTRIES), format_func=lambda c: f"{FLAGS[c]} {COUNTRIES[c]}", index=0)
    b = c2.selectbox("Country B", [c for c in COUNTRIES if c != a],
                     format_func=lambda c: f"{FLAGS[c]} {COUNTRIES[c]}", index=0)
    ai = load_ai()
    if ai is None:
        st.warning("No saved AI results yet. Run `python -m pipeline.label --run 1`.")
        return
    ai = ai[ai.ai.isin(["Same", "Partial"])]
    ai = ai[((ai.req_id_a.str[:2] == a) & (ai.req_id_b.str[:2] == b)) |
            ((ai.req_id_a.str[:2] == b) & (ai.req_id_b.str[:2] == a))]

    def matches(rid):
        m = ai[(ai.req_id_a == rid) | (ai.req_id_b == rid)]
        return [(row.req_id_b if row.req_id_a == rid else row.req_id_a, row.ai, row.reason, row.runs_agree)
                for row in m.itertuples()]

    ra, rb = reqs[reqs.country == a], reqs[reqs.country == b]
    same = (ai.ai == "Same").sum()
    gaps_a = sum(1 for r in ra.req_id if not matches(r))
    gaps_b = sum(1 for r in rb.req_id if not matches(r))
    k = st.columns(4)
    k[0].metric("🟢 Same duty", int(same))
    k[1].metric("🟡 Partly the same", int(len(ai) - same))
    k[2].metric(f"Only in {COUNTRIES[a]}", gaps_a)
    k[3].metric(f"Only in {COUNTRIES[b]}", gaps_b)

    def fastest(rows):
        r = rows[rows.theme == "notify_regulator"]
        r = r[r.deadline.str.contains(r"\d", regex=True)]
        return r.iloc[0] if len(r) else None

    fa, fb = fastest(ra), fastest(rb)
    if fa is not None and fb is not None:
        st.info(f"⏱ **Regulator deadline:** {FLAGS[a]} {COUNTRIES[a]}: {fa.deadline} ({fa.provision}) · "
                f"{FLAGS[b]} {COUNTRIES[b]}: {fb.deadline} ({fb.provision})")

    only_gaps = st.toggle("Show only differences and gaps", value=False)
    for theme, (icon, title) in THEMES.items():
        ta, tb = ra[ra.theme == theme], rb[rb.theme == theme]
        if ta.empty and tb.empty:
            continue
        st.markdown(f'<div class="theme-h">{icon} {title}</div>', unsafe_allow_html=True)
        cols = st.columns(2)
        for col, rows, here, other in ((cols[0], ta, a, b), (cols[1], tb, b, a)):
            with col:
                st.markdown(f"**{FLAGS[here]} {COUNTRIES[here]}**")
                if rows.empty:
                    st.caption("No duty in this category.")
                for r in rows.itertuples():
                    ms = matches(r.req_id)
                    if only_gaps and any(lab == "Same" for _, lab, _, _ in ms):
                        continue
                    extra = ""
                    if not ms:
                        extra = f'<div class="m m-gap">🔴 <b>Gap:</b> no matching duty in {COUNTRIES[other]}</div>'
                    for rid, lab, reason, agree in ms:
                        icon_m = "🟢" if lab == "Same" else "🟡"
                        flag = " · <i>AI runs disagreed</i>" if not agree else ""
                        extra += (f'<div class="m m-{lab}">{icon_m} <b>{lab}</b> as <code>{esc(rid)}</code>{flag}'
                                  f'<br>{esc(reason)}</div>')
                    duty_card(r, r.req_id, extra)
    st.caption("Matches are AI labels (majority of 3 Gemini runs). The Validation lab shows how far to trust them.")


def page_validation():
    st.markdown("""<div class="bm-hero"><h1>🔬 Validation lab</h1>
<p>How often does the AI's matching agree with a human who read the law?</p></div>""", unsafe_allow_html=True)
    files = sorted((f for f in RESULTS.glob("metrics_*.json") if "_" not in f.stem[8:]), reverse=True)
    if not files:
        st.warning("No evaluation yet. Finish hand labels, then run `python -m pipeline.evaluate --name pilot2 ...`.")
        return
    names = [f.stem.replace("metrics_", "") for f in files]
    name = st.radio("Test set", names, horizontal=True,
                    format_func=lambda n: n.replace("pilot", "Pilot ") + (" (trial run)" if n == "pilot1" else ""))
    m = json.loads((RESULTS / f"metrics_{name}.json").read_text())
    ev = pd.read_csv(RESULTS / f"eval_pairs_{name}.csv")
    llm, emb, con = m["llm_majority"], m["embedding_baseline"], m["consistency"]
    allc = m.get("consistency_all_pairs", {"pairs": llm["n"], "all_agree_share": con["all_agree_share"]})
    n = llm["n"]
    k = st.columns(4)
    k[0].metric("Exact label agreement", f"{round(llm['accuracy'] * n)} / {n}", f"{llm['accuracy']:.0%}", delta_color="off")
    k[1].metric("Match vs no-match agreement", f"{round(m.get('match_agreement', 0) * n)} / {n}",
                f"{m.get('match_agreement', 0):.0%}", delta_color="off")
    k[2].metric("Cohen's kappa", f"{llm['cohen_kappa']:.2f}")
    k[3].metric(f"Same answer in all 3 runs", f"{allc['all_agree_share']:.0%}", f"{allc['pairs']} pairs", delta_color="off")
    st.caption(f"Scored on {m.get('scope')}: {n} pairs hand-labelled by one person. Model {m['model']}, prompt "
               f"{m['prompt_version']}. A larger, double-labelled test set is future work.")

    t1, t2, t3 = st.tabs(["📊 Scores", "🔎 Every pair", "❌ Look at a mistake"])
    with t1:
        left, right = st.columns(2)
        with left:
            st.markdown("**AI vs embeddings-only baseline**")
            comp = pd.DataFrame({
                "LLM (Gemini)": [llm["accuracy"], m.get("match_agreement", float("nan")),
                                 llm["match_binary"]["precision"], llm["match_binary"]["recall"], llm["cohen_kappa"]],
                "Embeddings only": [emb["accuracy"], float("nan"), emb["match_binary"]["precision"],
                                    emb["match_binary"]["recall"], emb["cohen_kappa"]]},
                index=["Exact agreement", "Match agreement", "Match precision", "Match recall", "Kappa"])
            st.dataframe(comp.style.format("{:.2f}", na_rep="–"), width="stretch")
            st.caption("Baseline thresholds are tuned on the same pairs, so the baseline is optimistic.")
        with right:
            st.markdown("**Confusion matrix** (rows = human, columns = AI)")
            cm = pd.DataFrame(llm["confusion"], index=[f"Human: {l}" for l in LABELS], columns=[f"AI: {l}" for l in LABELS])
            top = max(1, cm.values.max())
            shade = lambda v: f"background-color: rgba(29,79,122,{0.08 + 0.7 * v / top:.2f}); color: {'#fff' if v / top > .5 else '#101828'}"
            st.dataframe(cm.style.map(shade), width="stretch")
    with t2:
        show = st.radio("Show", ["All pairs", "Disagreements", "AI runs disagreed"], horizontal=True)
        view = ev if show == "All pairs" else ev[~ev.correct] if show == "Disagreements" else ev[~ev.runs_agree]
        st.dataframe(view[["pair_id", "req_id_a", "req_id_b", "hand", "ai", "embed_pred", "cosine", "ai_reason"]]
                     .rename(columns={"hand": "human", "embed_pred": "embeddings"}), hide_index=True, width="stretch")
    with t3:
        wrong = ev[~ev.correct]
        if wrong.empty:
            st.success("No disagreements in this set.")
        else:
            pid = st.selectbox("Pair", wrong.pair_id)
            w = wrong[wrong.pair_id == pid].iloc[0]
            st.markdown(f"Human said **{w.hand}**, AI said **{w.ai}**.  \nAI reason: _{w.ai_reason}_")
            idx = load_reqs().set_index("req_id")
            c1, c2 = st.columns(2)
            for col, rid in ((c1, w.req_id_a), (c2, w.req_id_b)):
                with col:
                    r = idx.loc[rid]
                    st.markdown(f"**{FLAGS[r.country]} {COUNTRIES[r.country]}**")
                    duty_card(r, rid)


def page_label():
    st.markdown("""<div class="bm-hero"><h1>✍️ Label pairs</h1>
<p>Read both duties and decide: Same, Partial or Different. AI answers are never shown here.</p></div>""",
                unsafe_allow_html=True)
    st.warning("Label from the legal text only. Don't open the Comparison or Validation pages until you've finished.")
    which = st.selectbox("Label set", list(LABEL_FILES))
    path = DATA / LABEL_FILES[which]
    lab = pd.read_csv(path, dtype=str).fillna("")
    idx = load_reqs().set_index("req_id")
    done = (lab.label != "").sum()
    st.progress(done / len(lab), text=f"{done} of {len(lab)} labelled")
    who = st.text_input("Your name", value=st.session_state.get("who", ""))
    st.session_state.who = who
    st.markdown("**Same**: same duty, same trigger, comparable deadline · **Partial**: same purpose but a different "
                "trigger, deadline, scope or audience · **Different**: a different duty")
    todo = lab.index[lab.label == ""]
    start = int(todo[0]) if len(todo) else 0
    choice = st.selectbox("Pair", lab.pair_id, index=start,
                          format_func=lambda p: f"{p} {'✓' if lab.loc[lab.pair_id == p, 'label'].iloc[0] else ''}")
    row = lab[lab.pair_id == choice].iloc[0]
    c1, c2 = st.columns(2)
    for col, rid in ((c1, row.req_id_a), (c2, row.req_id_b)):
        r = idx.loc[rid]
        with col:
            st.markdown(f"**{FLAGS[r.country]} {COUNTRIES[r.country]}** · {r.instrument}, {r.provision}")
            st.markdown(f"> {r.duty_text}")
            st.caption(f"Trigger: {r.trigger or '–'} · Deadline: {r.deadline or '–'} · Who: {r.duty_holder}")
    current = row.label if row.label in LABELS else None
    label = st.radio("Label", LABELS, index=LABELS.index(current) if current else None, horizontal=True)
    note = st.text_input("Note (optional)", value=row.note)
    if st.button("Save and next", type="primary", disabled=not (label and who)):
        lab.loc[lab.pair_id == choice, ["label", "labeller", "note"]] = [label, who, note]
        lab.to_csv(path, index=False)
        st.rerun()
    if len(todo) == 0:
        st.success(f"All done. Push `{path.relative_to(ROOT)}` to GitHub.")


st.sidebar.markdown("## 🗺️ BreachMap")
page = st.sidebar.radio("View", ["Comparison", "Validation lab", "Label pairs"])
st.sidebar.divider()
st.sidebar.caption("🇸🇬 Singapore · 🇲🇾 Malaysia · 🇮🇳 India · breach duties only")
st.sidebar.caption(DISCLAIMER)
{"Comparison": page_compare, "Validation lab": page_validation, "Label pairs": page_label}[page]()
