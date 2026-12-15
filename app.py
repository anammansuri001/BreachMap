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
from ui import CSS, FLAG, ICON, esc, footer, hero, section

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
    if not runs:
        return None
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
    st.markdown(hero("respond", PAGES, "Breach response planner",
                     "Breached? Know who to tell, <em>by&nbsp;when.</em>",
                     "Tell us what leaked and when you found out. BreachMap reads the breach rules of Singapore, "
                     "Malaysia and India and hands you a dated plan, with every step traced to the law.",
                     art=True, chips=[("Singapore PDPA", "#f2603f"), ("Malaysia PDPA", "#ffc145"), ("India DPDP", "#a9d8c0")]),
                unsafe_allow_html=True)
    st.markdown('<div id="plan"></div>', unsafe_allow_html=True)

    st.markdown(section("01", "Describe the breach", "Pre-filled with the Kopi Cloud example. Change anything."), unsafe_allow_html=True)
    with st.form("scenario", border=False):
        c1, c2, c3 = st.columns([1.05, 1.1, 1], gap="large")
        with c1:
            countries = st.multiselect("Where do the affected people live?", list(COUNTRIES), default=["SG", "MY"],
                                       format_func=COUNTRIES.get)
            role = st.radio("Your role", ["controller", "processor"],
                            format_func=lambda r: "We own the data" if r == "controller" else "We process it for a client")
            protected = st.checkbox("The data was encrypted", help="Or you have already taken steps that make serious harm unlikely.")
        with c2:
            st.markdown('<div style="font-weight:600;font-size:.88rem;margin-bottom:.35rem;color:#1e293b">What data was exposed?</div>',
                        unsafe_allow_html=True)
            picked = [k for k, (lbl, _) in DATA_TYPES.items()
                      if st.checkbox(lbl, value=k in ("contact", "id"), key=f"dt_{k}")]
        with c3:
            affected = st.number_input("How many people are affected?", min_value=1, max_value=100_000_000, value=3200,
                                       step=100, help="Your best estimate is fine.")
            zone = st.selectbox("Time zone", list(ZONES))
            tz = timezone(timedelta(hours=ZONES[zone]))
            now = datetime.now(tz).replace(tzinfo=None, second=0, microsecond=0)
            d = st.date_input("When did you find out?", value=(now - timedelta(days=1)).date(), format="DD/MM/YYYY",
                              min_value=date(2020, 1, 1), max_value=now.date())
            t = st.time_input("At what time?", value=time(9, 30), step=900)
        go = st.form_submit_button("Build my response plan")
    if go:
        st.session_state.plan = True
    if not st.session_state.get("plan"):
        st.markdown('<div class="banner info">Fill in the form and press <b>Build my response plan</b>.</div>',
                    unsafe_allow_html=True)
        return
    problems = []
    if not countries:
        problems.append("Pick at least one country where affected people live.")
    if not picked:
        problems.append("Tick at least one type of data that was exposed.")
    found = datetime.combine(d or now.date(), t or time(9, 0))
    if found > now:
        problems.append(f"The discovery time is in the future. It is now {fmt_dt(now)} in {zone.split(' (')[0]}.")
    if problems:
        st.markdown('<div class="banner"><b>Check the form:</b><br>' + "<br>".join(esc(p) for p in problems) + "</div>",
                    unsafe_allow_html=True)
        return
    s = Scenario(countries=countries, data_types=picked, affected=int(affected or 1),
                 found_at=found, role=role, protected=protected)
    results = run(s, reqs)

    st.markdown(section("02", "Do you have to report?", "One verdict per country."), unsafe_allow_html=True)
    cards = []
    for a in results:
        if not a.in_force:
            cls, tag, txt = "amber", '<span class="tag t-amber">Not yet in force</span>', a.note
        elif role == "processor":
            cls, tag, txt = "grey", '<span class="tag t-grey">Tell your client</span>', a.note
        elif a.notifiable:
            cls, tag, txt = "red", '<span class="tag t-red">Must report</span>', "Reportable because " + "; ".join(a.why) + "."
        else:
            cls, tag, txt = "green", '<span class="tag t-green">No report needed</span>', "Below the thresholds. Keep a record of your assessment."
        cards.append(f'<div class="vcard {cls}"><div class="h">{flag(a.country)}{COUNTRIES[a.country]}{tag}</div>'
                     f'<div class="s">{esc(txt)}</div></div>')
    st.markdown(f'<div class="verdict">{"".join(cards)}</div>', unsafe_allow_html=True)

    dated = sorted([(x.due, a.country, x) for a in results for x in a.steps if x.due and x.applies and a.in_force],
                   key=lambda z: z[0])
    if dated:
        st.markdown(section("03", "Your deadlines", f"In {zone.split(' (')[0]}, soonest first."), unsafe_allow_html=True)
        items = "".join(
            f'<div class="dcard" style="animation-delay:{i * .06:.2f}s"><div class="cal"><div class="day"><div class="m">{due:%b}</div>'
            f'<div class="d">{due:%d}</div></div><div><div class="time">{due:%a, %H:%M}</div>'
            f'<div class="cd {"late" if due < now else ""}">{rel(due, now)}</div></div></div>'
            f'<div class="what">{flag(c)}{esc(x.title)}</div></div>' for i, (due, c, x) in enumerate(dated))
        st.markdown(f'<div class="dl">{items}</div>', unsafe_allow_html=True)
        if any(due < now for due, _, _ in dated):
            st.markdown('<div class="banner" style="margin-top:1rem"><b>Some deadlines have already passed.</b> Notify as '
                        'soon as you can and explain the delay. Malaysia asks for written reasons with evidence '
                        '(PDP Breach Guideline para 7.7).</div>', unsafe_allow_html=True)
        st.caption("Singapore's PDPC clock starts when you finish your assessment. The date shown assumes you finish "
                   "it on the day you find out.")

    st.markdown(section("04", "Your checklist", "Every step links to the law it comes from."), unsafe_allow_html=True)
    tabs = st.tabs([COUNTRIES[a.country] for a in results] + ["Shared vs unique duties"])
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
    st.markdown(hero("compare", PAGES, "Compare laws", "Where do the rules <em class=\"sun\">overlap?</em>",
                     "Pick two countries. AI matches each duty to the closest duty in the other country (majority of "
                     "three runs). A duty with no match is a gap you have to handle separately.", small=True),
                unsafe_allow_html=True)
    c1, c2, _ = st.columns([1, 1, 2])
    a = c1.selectbox("Country A", list(COUNTRIES), format_func=COUNTRIES.get, index=0)
    b = c2.selectbox("Country B", [c for c in COUNTRIES if c != a], format_func=COUNTRIES.get, index=0)
    ai = load_ai()
    if ai is None:
        st.markdown('<div class="banner">No saved AI results found in results/.</div>', unsafe_allow_html=True)
        return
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
    st.markdown(hero("validate", PAGES, "Validation", "Can you <em class=\"sun\">trust</em> the AI?",
                     "A person read pairs of duties and labelled them Same, Partial or Different without seeing the AI. "
                     "These scores compare the AI with that person. Both test sets are small pilots.", small=True),
                unsafe_allow_html=True)
    files = sorted((f for f in RESULTS.glob("metrics_*.json") if "_" not in f.stem[8:]), reverse=True)
    names = [f.stem.replace("metrics_", "") for f in files]
    if not names:
        st.markdown('<div class="banner">No evaluation results found in results/.</div>', unsafe_allow_html=True)
        return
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
    def pct(v):
        return "–" if v is None else f"{v:.2f}"
    rows = [("Exact agreement", llm["accuracy"], emb["accuracy"]),
            ("Match vs no-match agreement", m.get("match_agreement"), None),
            ("Match precision", llm["match_binary"]["precision"], emb["match_binary"]["precision"]),
            ("Match recall", llm["match_binary"]["recall"], emb["match_binary"]["recall"]),
            ("Cohen's kappa", llm["cohen_kappa"], emb["cohen_kappa"])]
    comp = "".join(f"<tr><td>{l}</td><td><b>{pct(a)}</b></td><td>{pct(b)}</td></tr>" for l, a, b in rows)
    top = max(1, max(max(r) for r in llm["confusion"]))
    cm = "".join("<tr><td style=\"white-space:nowrap\"><b>Human: " + LABELS[i] + "</b></td>" + "".join(
        f'<td style="text-align:center;font-weight:700;background:rgba(242,96,63,{0.08 + 0.8 * v / top:.2f});'
        f'color:#13203a">{v}</td>' for v in row) + "</tr>"
                 for i, row in enumerate(llm["confusion"]))
    c1, c2 = st.columns([1, 1], gap="large")
    c1.markdown(f'<table class="mx"><tr><th></th><th>LLM (Gemini)</th><th>Embeddings only</th></tr>{comp}</table>',
                unsafe_allow_html=True)
    c2.markdown('<table class="mx"><tr><th></th>' + "".join(f'<th style="text-align:center">AI: {l}</th>' for l in LABELS)
                + f"</tr>{cm}</table>", unsafe_allow_html=True)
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
    st.markdown(hero("method", PAGES, "Method", "How BreachMap <em class=\"sun\">works</em>",
                     "What the prototype does, how it was tested, and where it stops.", small=True), unsafe_allow_html=True)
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
    st.markdown(hero("label", PAGES, "Labelling tool", "Label pairs <em class=\"sun\">blind</em>",
                     "Read both duties and choose Same, Partial or Different. AI answers are never shown here.", small=True),
                unsafe_allow_html=True)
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
try:
    {"respond": page_respond, "compare": page_compare, "validate": page_validate, "method": page_method,
     "label": page_label}[page]()
except Exception as e:  # never show a traceback to the user
    if type(e).__name__ in ("RerunException", "StopException", "RerunData"):
        raise
    print(f"BreachMap error on page {page}: {e!r}")
    st.markdown('<div class="banner"><b>Something went wrong on this page.</b> Reload it, or go back to '
                '<a href="?page=respond" target="_self">Breach response</a>. Your data is not stored.</div>',
                unsafe_allow_html=True)
st.markdown(footer(), unsafe_allow_html=True)
