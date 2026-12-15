"""BreachMap. Run with:  python -m streamlit run app.py

Pages (top navigation):
- Breach response: enter your situation, get a dated notification checklist with official sources
- Compare laws: two countries side by side, AI-matched overlaps and gaps
- Validation: how often the AI matching agrees with a human reader
- Method: what the prototype does and its limits
- Labelling tool (footer link): blind hand-labelling, never shows AI output

Everything reads saved CSV / JSON files, so it runs with no API key.
"""
import json
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path

import pandas as pd
import streamlit as st

from breach_logic import DATA_TYPES, Scenario, run
from ui import CSS, FLAG, ICON, esc, footer, navbar

ROOT = Path(__file__).parent
DATA, RESULTS = ROOT / "data", ROOT / "results"
COUNTRIES = {"SG": "Singapore", "MY": "Malaysia", "IN": "India"}
THEMES = {"notify_regulator": "Notify the regulator", "notify_individuals": "Notify affected people",
          "notify_controller": "Processor tells the controller", "security_safeguards": "Security safeguards",
          "records": "Records"}
AUDIENCE = {"regulator": "Regulator", "individuals": "Affected people", "controller": "Your client",
            "internal": "Internal steps"}
LABELS = ["Same", "Partial", "Different"]
PAGES = {"respond": "Breach response", "compare": "Compare laws", "validate": "Validation", "method": "Method"}
ZONES = {"Singapore / Malaysia time (UTC+8)": 8.0, "India time (UTC+5:30)": 5.5}

st.set_page_config(page_title="BreachMap", page_icon=str(ROOT / "assets" / "favicon.png"), layout="wide",
                   initial_sidebar_state="collapsed")
st.markdown(CSS, unsafe_allow_html=True)


@st.cache_data
def load_reqs():
    return pd.read_csv(DATA / "requirements.csv").fillna("")


@st.cache_data
def load_ai():
    runs = sorted(RESULTS.glob("ai_labels_run*.csv"))
    ai = pd.concat([pd.read_csv(f) for f in runs])
    pairs = pd.read_csv(DATA / "pairs.csv")
    pairs["ai"] = pairs.pair_id.map(ai.groupby("pair_id").label.agg(lambda s: s.mode()[0]))
    pairs["reason"] = pairs.pair_id.map(ai[ai.run == ai.run.min()].set_index("pair_id").reason)
    return pairs


def flag(c):
    return FLAG[c]


def fmt_dt(d: datetime) -> str:
    return d.strftime("%a %d %b %Y, %H:%M")


def rel(d: datetime, now: datetime) -> str:
    delta = d - now
    h = delta.total_seconds() / 3600
    if h < 0:
        return "passed"
    if h < 48:
        return f"in {h:.0f} hours"
    return f"in {delta.days} days"


def sources(req_ids, reqs):
    idx = reqs.set_index("req_id")
    seen, out = set(), []
    for r in req_ids:
        row = idx.loc[r]
        key = (row.instrument, row.provision)
        if key in seen:
            continue
        seen.add(key)
        short = ("PDPC Guide" if row.instrument.startswith("PDPC Guide") else
                 "PDP Breach Guideline" if row.instrument.startswith("PDP Guideline") else
                 row.instrument.split(" (")[0].replace("Personal Data Protection", "PDP"))
        if short == "PDPC Guide" and "PDPC Guide" in seen:
            continue
        seen.add(short)
        out.append(f'<a href="{esc(row.source_url)}" target="_blank">{esc(short)} {esc(row.provision)} {ICON["external"]}</a>')
    return "".join(out)


# ---------------------------------------------------------------- Breach response
def page_respond():
    reqs = load_reqs()
    st.markdown('<div class="eyebrow">Breach response planner</div>', unsafe_allow_html=True)
    st.markdown("# You've had a data breach. Who do you tell, and by when?")
    st.markdown('<p class="lead">Describe what happened. BreachMap works out which notification duties apply in '
                'Singapore, Malaysia and India, turns the deadlines into dates, and links every step to the law it comes from.</p>',
                unsafe_allow_html=True)

    left, right = st.columns([5, 7], gap="large")
    with left:
        with st.container(border=True):
            st.markdown("### Your situation")
            countries = st.multiselect("Where do the affected people live?", list(COUNTRIES), default=["SG", "MY"],
                                       format_func=COUNTRIES.get)
            role = st.radio("Your role", ["controller", "processor"], horizontal=True,
                            format_func=lambda r: "We own the data" if r == "controller" else "We process it for a client")
            st.markdown("**What data was exposed?**")
            picked = [k for k, (lbl, _) in DATA_TYPES.items()
                      if st.checkbox(lbl, value=k in ("contact", "id"), key=f"dt_{k}")]
            affected = st.number_input("Roughly how many people are affected?", min_value=1, value=3200, step=100)
            zone = st.selectbox("Time zone", list(ZONES))
            tz = timezone(timedelta(hours=ZONES[zone]))
            now = datetime.now(tz).replace(tzinfo=None, second=0, microsecond=0)
            c1, c2 = st.columns(2)
            d = c1.date_input("When did you find out?", value=(now - timedelta(hours=20)).date(), format="DD/MM/YYYY")
            t = c2.time_input("Time", value=time(9, 30), step=900)
            protected = st.checkbox("The data was encrypted, or we have already made serious harm unlikely")
            st.caption("Pre-filled example: Kopi Cloud, a 40-person SaaS firm, left a storage bucket open and exposed "
                       "3,200 customer records with names, emails and ID numbers.")
    if not countries:
        with right:
            st.markdown('<div class="banner info">Pick at least one country.</div>', unsafe_allow_html=True)
        return
    s = Scenario(countries=countries, data_types=picked or ["contact"], affected=int(affected),
                 found_at=datetime.combine(d, t), role=role, protected=protected)
    results = run(s, reqs)

    with right:
        st.markdown("### What this means")
        cards = []
        for a in results:
            if not a.in_force:
                tag, txt = '<span class="tag t-amber">Not yet in force</span>', a.note
            elif role == "processor":
                tag, txt = '<span class="tag t-grey">Tell your client</span>', a.note
            elif a.notifiable:
                tag, txt = '<span class="tag t-red">Must report</span>', "Reportable because " + "; ".join(a.why) + "."
            else:
                tag, txt = '<span class="tag t-green">No report needed</span>', "Below the thresholds. Keep a record of your assessment."
            cards.append(f'<div class="vcard"><div class="h">{flag(a.country)}{COUNTRIES[a.country]}{tag}</div>'
                         f'<div class="s">{esc(txt)}</div></div>')
        st.markdown(f'<div class="verdict">{"".join(cards)}</div>', unsafe_allow_html=True)

        dated = sorted([(x.due, a.country, x) for a in results for x in a.steps if x.due and x.applies and a.in_force],
                       key=lambda z: z[0])
        if dated:
            st.markdown("### Deadlines")
            items = "".join(
                f'<div class="tl-item {"past" if due < now else ""}"><div class="tl-when">{fmt_dt(due)}'
                f'<span class="rel">{rel(due, now)}</span></div>'
                f'<div class="tl-what">{flag(c)}{esc(x.title)}</div></div>' for due, c, x in dated)
            st.markdown(f'<div class="tl">{items}</div>', unsafe_allow_html=True)
            st.caption(f"Times in {zone.split(' (')[0]}. Singapore's PDPC clock runs from when you finish your assessment; "
                       "the date shown assumes you finish it the day you find out.")

    st.markdown("## Your checklist")
    tabs = st.tabs([COUNTRIES[a.country] for a in results] + ["Shared and unique duties"])
    for tab, a in zip(tabs, results):
        with tab:
            if a.note:
                st.markdown(f'<div class="banner {"info" if a.in_force else ""}">{esc(a.note)}</div>', unsafe_allow_html=True)
            for x in a.steps:
                off = not x.applies or not a.in_force
                due = f"<b>{fmt_dt(x.due)}</b>" if x.due and not off else ""
                why = f'<div class="why">{esc(x.reason)}</div>' if not x.applies and x.reason else ""
                st.markdown(
                    f'<div class="step {"off" if off else ""}"><div class="icw">{ICON[x.audience]}</div>'
                    f'<div><div class="t">{esc(x.title)}</div><div class="d">{esc(x.detail)}</div>{why}'
                    f'<div class="src">{sources(x.req_ids, reqs)}</div></div>'
                    f'<div class="due">{due}<span>{esc(x.due_text)}</span></div></div>', unsafe_allow_html=True)
    with tabs[-1]:
        st.markdown(matrix(results), unsafe_allow_html=True)
        st.caption("Shared: every selected country has a duty of this kind, though deadlines and triggers differ. "
                   "Unique: only one country has it.")
    st.write("")
    st.download_button("Download this checklist", checklist_text(s, results, zone), file_name="breach-checklist.txt")


def matrix(results):
    rows = []
    for aud, label in AUDIENCE.items():
        cells, have = [], 0
        for a in results:
            steps = [x for x in a.steps if x.audience == aud]
            if steps:
                have += 1
                txt = "<br>".join(f"{esc(x.title)}<br><span style='color:#5b6470'>{esc(x.due_text)}</span>" for x in steps)
                if not a.in_force:
                    txt += '<br><span class="badge">not yet in force</span>'
                cells.append(f"<td>{txt}</td>")
            else:
                cells.append('<td class="na">No duty</td>')
        if have == 0:
            continue
        kind = "Shared" if have == len(results) else "Unique" if have == 1 else "Partly shared"
        rows.append(f"<tr><td><b>{label}</b><br><span class='badge' style='margin-left:0'>{kind}</span></td>{''.join(cells)}</tr>")
    head = "".join(f"<th>{flag(a.country)}{COUNTRIES[a.country]}</th>" for a in results)
    return f'<table class="mx"><tr><th>Who you tell</th>{head}</tr>{"".join(rows)}</table>'


def checklist_text(s, results, zone):
    reqs = load_reqs().set_index("req_id")
    lines = ["BreachMap checklist (research prototype, not legal advice)",
             f"Breach found: {fmt_dt(s.found_at)} ({zone}) | People affected: {s.affected:,}", ""]
    for a in results:
        lines.append(f"== {COUNTRIES[a.country]} ==")
        if a.note:
            lines.append(a.note)
        for x in a.steps:
            mark = "[ ]" if x.applies and a.in_force else "[n/a]"
            due = f" | due {fmt_dt(x.due)}" if x.due and x.applies else ""
            lines.append(f"{mark} {x.title} | {x.due_text}{due}")
            for r in dict.fromkeys(x.req_ids):
                lines.append(f"      {reqs.loc[r].instrument} {reqs.loc[r].provision}: {reqs.loc[r].source_url}")
        lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------- Compare
def duty_html(r, extra=""):
    meta = " · ".join(x for x in [f"Deadline: {esc(r.deadline)}" if r.deadline else "",
                                  f"When: {esc(r.trigger)}" if r.trigger else ""] if x)
    status = '<span class="badge">not yet in force</span>' if r.in_force == "not_yet" else ""
    return (f'<div class="duty"><div class="ref">{esc(r.instrument)}, {esc(r.provision)}'
            f'<span class="badge">{esc(r.binding)}</span>{status}</div><div class="sum">{esc(r.plain_summary)}</div>'
            f'<div class="meta">{meta}</div><div class="meta" style="margin-top:.3rem">'
            f'<a href="{esc(r.source_url)}" target="_blank">Official source {ICON["external"]}</a></div>{extra}</div>')


def page_compare():
    reqs = load_reqs()
    st.markdown('<div class="eyebrow">Compare laws</div>', unsafe_allow_html=True)
    st.markdown("# Where do the breach rules overlap?")
    st.markdown('<p class="lead">Pick two countries. AI matches each duty to the closest duty in the other country '
                '(majority of three runs). A duty with no match is a gap you have to handle separately.</p>', unsafe_allow_html=True)
    c1, c2, _ = st.columns([1, 1, 2])
    a = c1.selectbox("Country A", list(COUNTRIES), format_func=COUNTRIES.get, index=0)
    b = c2.selectbox("Country B", [c for c in COUNTRIES if c != a], format_func=COUNTRIES.get, index=0)
    ai = load_ai()
    ai = ai[ai.ai.isin(["Same", "Partial"])]
    ai = ai[((ai.req_id_a.str[:2] == a) & (ai.req_id_b.str[:2] == b)) | ((ai.req_id_a.str[:2] == b) & (ai.req_id_b.str[:2] == a))]
    idx = reqs.set_index("req_id")

    def matches(rid):
        m = ai[(ai.req_id_a == rid) | (ai.req_id_b == rid)]
        return [(x.req_id_b if x.req_id_a == rid else x.req_id_a, x.ai, x.reason) for x in m.itertuples()]

    ra, rb = reqs[reqs.country == a], reqs[reqs.country == b]
    vals = [(ai.ai == "Same").sum(), (ai.ai == "Partial").sum(),
            sum(not matches(r) for r in ra.req_id), sum(not matches(r) for r in rb.req_id)]
    for col, v, l in zip(st.columns(4), vals, ["Same duty", "Partly the same", f"Only in {COUNTRIES[a]}", f"Only in {COUNTRIES[b]}"]):
        col.markdown(f'<div class="kpi"><div class="v">{v}</div><div class="l">{l}</div></div>', unsafe_allow_html=True)
    st.write("")
    for theme, title in THEMES.items():
        ta, tb = ra[ra.theme == theme], rb[rb.theme == theme]
        if ta.empty and tb.empty:
            continue
        st.markdown(f"### {title}")
        cols = st.columns(2, gap="medium")
        for col, rows, here, other in ((cols[0], ta, a, b), (cols[1], tb, b, a)):
            with col:
                st.markdown(f"<div style='font-weight:600;margin-bottom:.4rem'>{flag(here)}{COUNTRIES[here]}</div>",
                            unsafe_allow_html=True)
                if rows.empty:
                    st.markdown('<div class="duty" style="color:#9aa0a6">No duty in this category.</div>', unsafe_allow_html=True)
                for r in rows.itertuples():
                    ms = matches(r.req_id)
                    extra = "".join(
                        f'<div class="match {lab}"><b>{lab}</b> as {esc(idx.loc[rid].instrument.split(" (")[0])} '
                        f'{esc(idx.loc[rid].provision)}. {esc(reason)}</div>' for rid, lab, reason in ms)
                    if not ms:
                        extra = f'<div class="match gap"><b>Gap.</b> No matching duty in {COUNTRIES[other]}.</div>'
                    st.markdown(duty_html(r, extra), unsafe_allow_html=True)


# ---------------------------------------------------------------- Validation
def page_validate():
    st.markdown('<div class="eyebrow">Validation</div>', unsafe_allow_html=True)
    st.markdown("# Can you trust the AI matching?")
    st.markdown('<p class="lead">A person read pairs of duties and labelled them Same, Partial or Different without seeing '
                'the AI. These scores compare the AI with that person. Both test sets are small pilots.</p>', unsafe_allow_html=True)
    files = sorted((f for f in RESULTS.glob("metrics_*.json") if "_" not in f.stem[8:]), reverse=True)
    names = [f.stem.replace("metrics_", "") for f in files]
    name = st.radio("Test set", names, horizontal=True,
                    format_func=lambda n: {"pilot2": "Pilot 2 (13 random pairs)", "pilot1": "Pilot 1 (trial run, 12 pairs)"}.get(n, n))
    m = json.loads((RESULTS / f"metrics_{name}.json").read_text())
    ev = pd.read_csv(RESULTS / f"eval_pairs_{name}.csv")
    llm, emb = m["llm_majority"], m["embedding_baseline"]
    allc = m.get("consistency_all_pairs", {"pairs": llm["n"], "all_agree_share": m["consistency"]["all_agree_share"]})
    n = llm["n"]
    vals = [(f"{round(llm['accuracy'] * n)} / {n}", "Exact label agreement"),
            (f"{round(m.get('match_agreement', 0) * n)} / {n}", "Match vs no-match agreement"),
            (f"{llm['cohen_kappa']:.2f}", "Cohen's kappa"),
            (f"{allc['all_agree_share']:.0%}", f"Same answer in all 3 runs ({allc['pairs']} pairs)")]
    for col, (v, l) in zip(st.columns(4), vals):
        col.markdown(f'<div class="kpi"><div class="v">{v}</div><div class="l">{l}</div></div>', unsafe_allow_html=True)
    st.caption(f"Scored on {m.get('scope')}. One labeller. Model {m['model']}, prompt {m['prompt_version']}.")

    st.markdown("### AI against an embeddings-only baseline")
    comp = pd.DataFrame({
        "LLM (Gemini)": [llm["accuracy"], m.get("match_agreement"), llm["match_binary"]["precision"],
                         llm["match_binary"]["recall"], llm["cohen_kappa"]],
        "Embeddings only": [emb["accuracy"], float("nan"), emb["match_binary"]["precision"], emb["match_binary"]["recall"],
                            emb["cohen_kappa"]]},
        index=["Exact agreement", "Match agreement", "Match precision", "Match recall", "Kappa"])
    c1, c2 = st.columns([3, 2], gap="large")
    c1.dataframe(comp.style.format("{:.2f}", na_rep="–"), width="stretch")
    cm = pd.DataFrame(llm["confusion"], index=[f"Human: {l}" for l in LABELS], columns=[f"AI: {l}" for l in LABELS])
    c2.dataframe(cm, width="stretch")
    st.caption("Baseline thresholds are tuned on the same pairs, so the baseline is optimistic. "
               "Right: rows are the human label, columns the AI label.")

    st.markdown("### Every pair")
    show = st.radio("Show", ["All pairs", "Disagreements only"], horizontal=True)
    view = ev if show == "All pairs" else ev[~ev.correct]
    idx = load_reqs().set_index("req_id")
    view = view.assign(duty_a=view.req_id_a.map(idx.plain_summary), duty_b=view.req_id_b.map(idx.plain_summary))
    st.dataframe(view[["pair_id", "duty_a", "duty_b", "hand", "ai", "ai_reason"]]
                 .rename(columns={"pair_id": "Pair", "duty_a": "Duty A", "duty_b": "Duty B", "hand": "Human",
                                  "ai": "AI", "ai_reason": "AI reason"}), hide_index=True, width="stretch")


# ---------------------------------------------------------------- Method
def page_method():
    st.markdown('<div class="eyebrow">Method</div>', unsafe_allow_html=True)
    st.markdown("# How BreachMap works")
    st.markdown("""
<div class="panel">
<p><b>Research question.</b> How accurately and consistently can AI match data breach duties across different countries' laws?</p>
<p><b>1. Requirement library.</b> 30 breach duties from Singapore, Malaysia and India, taken only from statutes, regulations
and regulator guidelines. Each has the source text, a plain summary, its deadline and trigger, whether it is binding law or
guidance, and whether it is in force.</p>
<p><b>2. Breach response planner.</b> Applies the thresholds and deadlines in those duties to your situation: Singapore's
significant-harm and 500-person tests, Malaysia's significant-harm and 1,000-person tests, and India's report-every-breach rule.</p>
<p><b>3. AI matching.</b> Embeddings shortlist similar duties across countries. A language model (Gemini) then labels each
pair Same, Partial or Different with a reason. It runs three times so consistency can be measured.</p>
<p><b>4. Validation.</b> A person labels pairs without seeing the AI, and the two are compared.</p>
<p style="margin-bottom:0"><b>Limits.</b> Breach duties only. The planner simplifies the rules. Small pilot test sets with
one labeller. India's DPDP duties are not yet in force. Malaysia's 72-hour and 7-day deadlines come from a Commissioner
guideline. Laws change, and some summaries are still being checked word for word against the source.</p>
</div>""", unsafe_allow_html=True)


# ---------------------------------------------------------------- Labelling (footer link)
def page_label():
    st.markdown("# Labelling tool")
    st.markdown('<div class="banner">Label from the legal text only. Do not open the other pages until you have finished.</div>',
                unsafe_allow_html=True)
    files = {"Pilot 2 (13 pairs)": "hand_labels_pilot2.csv", "Full list (64 pairs)": "hand_labels.csv"}
    path = DATA / files[st.selectbox("Label set", list(files))]
    lab = pd.read_csv(path, dtype=str).fillna("")
    idx = load_reqs().set_index("req_id")
    done = (lab.label != "").sum()
    st.progress(done / len(lab), text=f"{done} of {len(lab)} labelled")
    who = st.text_input("Your name", value=st.session_state.get("who", ""))
    st.session_state.who = who
    todo = lab.index[lab.label == ""]
    choice = st.selectbox("Pair", lab.pair_id, index=int(todo[0]) if len(todo) else 0)
    row = lab[lab.pair_id == choice].iloc[0]
    for col, rid in zip(st.columns(2), (row.req_id_a, row.req_id_b)):
        r = idx.loc[rid]
        col.markdown(f"<div class='duty'><div class='ref'>{flag(r.country)}{COUNTRIES[r.country]} · {esc(r.instrument)}, "
                     f"{esc(r.provision)}</div><p>{esc(r.duty_text)}</p><div class='meta'>Trigger: {esc(r.trigger or '-')} · "
                     f"Deadline: {esc(r.deadline or '-')}</div></div>", unsafe_allow_html=True)
    cur = row.label if row.label in LABELS else None
    label = st.radio("Label", LABELS, index=LABELS.index(cur) if cur else None, horizontal=True)
    note = st.text_input("Note (optional)", value=row.note)
    if st.button("Save and next", type="primary", disabled=not (label and who)):
        lab.loc[lab.pair_id == choice, ["label", "labeller", "note"]] = [label, who, note]
        lab.to_csv(path, index=False)
        st.rerun()


page = st.query_params.get("page", "respond")
if page not in PAGES and page != "label":
    page = "respond"
st.markdown(navbar(page, PAGES), unsafe_allow_html=True)
{"respond": page_respond, "compare": page_compare, "validate": page_validate, "method": page_method,
 "label": page_label}[page]()
st.markdown(footer(), unsafe_allow_html=True)
