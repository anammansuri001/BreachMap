"""Visual building blocks: stylesheet, SVG flags and icons, navbar."""
import html

FLAG = {
    "SG": """<svg viewBox="0 0 30 20" class="flag"><rect width="30" height="10" fill="#EF3340"/><rect y="10" width="30" height="10" fill="#fff"/>
<circle cx="7.2" cy="5" r="3.4" fill="#fff"/><circle cx="8.6" cy="5" r="3.2" fill="#EF3340"/>
<g fill="#fff"><circle cx="11" cy="2.9" r=".7"/><circle cx="12.9" cy="4.2" r=".7"/><circle cx="12.2" cy="6.4" r=".7"/><circle cx="9.8" cy="6.4" r=".7"/><circle cx="9.1" cy="4.2" r=".7"/></g></svg>""",
    "MY": """<svg viewBox="0 0 28 14" class="flag">""" + "".join(
        f'<rect y="{i}" width="28" height="1" fill="{"#CC0001" if i % 2 == 0 else "#fff"}"/>' for i in range(14)) +
          """<rect width="14" height="8" fill="#010066"/><circle cx="5.2" cy="4" r="2.9" fill="#FC0"/><circle cx="6.1" cy="4" r="2.4" fill="#010066"/>
<polygon fill="#FC0" points="10.2,1.6 10.8,3.3 12.6,3.3 11.2,4.4 11.7,6.1 10.2,5.1 8.7,6.1 9.2,4.4 7.8,3.3 9.6,3.3"/></svg>""",
    "IN": """<svg viewBox="0 0 30 20" class="flag"><rect width="30" height="6.67" fill="#FF9933"/><rect y="6.67" width="30" height="6.67" fill="#fff"/>
<rect y="13.33" width="30" height="6.67" fill="#138808"/><circle cx="15" cy="10" r="2.6" fill="none" stroke="#000080" stroke-width=".5"/><circle cx="15" cy="10" r=".5" fill="#000080"/></svg>""",
}

_P = 'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"'
ICON = {
    "regulator": f'<svg viewBox="0 0 24 24" class="ic" {_P}><path d="M3 10l9-6 9 6"/><path d="M5 10v8M9.5 10v8M14.5 10v8M19 10v8"/><path d="M3 20h18"/></svg>',
    "individuals": f'<svg viewBox="0 0 24 24" class="ic" {_P}><circle cx="9" cy="8" r="3.2"/><path d="M3.5 19c.6-3.2 2.8-5 5.5-5s4.9 1.8 5.5 5"/><circle cx="17" cy="9" r="2.4"/><path d="M15.8 14.2c2.3.2 4 1.8 4.5 4.8"/></svg>',
    "controller": f'<svg viewBox="0 0 24 24" class="ic" {_P}><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>',
    "internal": f'<svg viewBox="0 0 24 24" class="ic" {_P}><rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1"/><path d="M8.5 10h7M8.5 14h7M8.5 18h4"/></svg>',
    "clock": f'<svg viewBox="0 0 24 24" class="ic" {_P}><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>',
    "external": f'<svg viewBox="0 0 24 24" class="ic-s" {_P}><path d="M14 4h6v6"/><path d="M20 4l-9 9"/><path d="M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>',
    "alert": f'<svg viewBox="0 0 24 24" class="ic" {_P}><path d="M12 3.5l9.5 16.5h-19z"/><path d="M12 10v4.5"/><circle cx="12" cy="17.2" r=".4" fill="currentColor"/></svg>',
    "check": f'<svg viewBox="0 0 24 24" class="ic" {_P}><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
    "minus": f'<svg viewBox="0 0 24 24" class="ic" {_P}><path d="M6 12h12"/></svg>',
}

LOGO = ""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,500;8..60,600;8..60,700&family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&display=swap');
:root { --ink:#1c1b19; --ink2:#3a3833; --muted:#5a554b; --rule:#cfc6b2; --paper:#f2ecdf; --sheet:#fbf8f1;
        --stamp:#b3261e; --blue:#24477a; --green:#3d6b45; --amber:#8a5a12; --brand:#1c1b19;
        --mono: 'IBM Plex Mono', 'JetBrains Mono', ui-monospace, monospace; --serif: 'Source Serif 4', 'DejaVu Serif', Georgia, serif; }
html, body, [class*="css"], .stApp, .stMarkdown, button, input, select, textarea, label { font-family: 'IBM Plex Sans', 'Inter', -apple-system, 'Segoe UI', sans-serif !important; }
.stApp { background-color: var(--paper); color: var(--ink);
         background-image: radial-gradient(rgba(60,50,30,.05) 1px, transparent 1px); background-size: 4px 4px; }
#MainMenu, footer, header[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stSidebar"], [data-testid="collapsedControl"], [data-testid="stStatusWidget"] { display:none !important; }
.block-container { padding-top: 0 !important; max-width: 1180px; }
h1, h2, h3 { font-family: var(--serif) !important; color: var(--ink); font-weight: 600 !important; letter-spacing: -.015em; }
h2 { font-size: 2rem !important; } h3 { font-size: 1.35rem !important; }
p, li { font-size: .95rem; line-height: 1.6; }
a { color: var(--blue); }
@keyframes stamp { 0% { opacity:0; transform: rotate(-8deg) scale(1.8); } 60% { opacity:.95; transform: rotate(-8deg) scale(.96); } 100% { opacity:.9; transform: rotate(-8deg) scale(1); } }
@keyframes ink { from { opacity:0; transform: translateY(6px);} to { opacity:1; transform:none; } }
@keyframes redact { from { width: 0 } }

/* masthead */
.hero { margin: 0 0 2.2rem 0; padding-top: 1.1rem; }
.nav { display:flex; align-items:flex-end; justify-content:space-between; border-bottom: 3px double var(--ink); padding-bottom:.7rem; }
.brand, .brand:hover { text-decoration:none !important; }
.brand { display:flex; align-items:baseline; gap:.7rem; color: var(--ink) !important; }
.brand b { font-family: var(--serif); font-weight:700; font-size: 1.9rem; letter-spacing:-.01em; line-height:1; }
.brand small { font-family: var(--mono); font-size:.7rem; color: var(--muted); letter-spacing:.08em; text-transform:uppercase; }
.nav-links { display:flex; font-family: var(--mono); font-size:.78rem; text-transform:uppercase; letter-spacing:.08em; }
.nav-links a { color: var(--ink2); text-decoration:none !important; padding: .2rem .9rem; border-left:1px solid var(--rule); }
.nav-links a:first-child { border-left:0; }
.nav-links a:hover { color: var(--stamp); }
.nav-links a.on { color: var(--stamp); text-decoration: underline !important; text-underline-offset: 5px; text-decoration-thickness: 2px; }
.meta-row { display:flex; justify-content:space-between; font-family: var(--mono); font-size:.76rem; color: var(--muted);
            text-transform:uppercase; letter-spacing:.08em; border-bottom:1px solid var(--ink); padding:.45rem 0; }
.hero-grid { display:grid; grid-template-columns: 1.15fr .85fr; gap: 3.2rem; align-items:start; margin-top: 2.2rem; }
.kicker { font-family: var(--mono); font-size:.78rem; color: var(--stamp); text-transform:uppercase; letter-spacing:.12em; animation: ink .5s ease both; }
.hero h1 { font-family: var(--serif) !important; color: var(--ink) !important; font-size: clamp(2.8rem, 5.4vw, 4.8rem) !important; line-height:1.02 !important;
           font-weight:700 !important; letter-spacing:-.025em !important; margin:.5rem 0 1.2rem 0 !important; padding:0 !important; animation: ink .6s .05s ease both; }
.hero.small h1 { font-size: clamp(2.4rem, 4.4vw, 3.8rem) !important; }
.hero.small .kicker { display:block; margin-top: 1.8rem; }
.hero h1 em { font-style: normal; color: var(--stamp); }
.hero .lead { color: var(--ink2); font-size: 1.1rem; max-width: 34rem; line-height:1.6; animation: ink .6s .12s ease both;
              border-left: 3px solid var(--ink); padding-left: 1rem; }
.cta { display:flex; gap:.7rem; margin-top: 1.8rem; flex-wrap:wrap; animation: ink .6s .18s ease both; }
.btn { font-family: var(--mono); font-size:.82rem; font-weight:600; text-transform:uppercase; letter-spacing:.08em; padding:.8rem 1.2rem;
       text-decoration:none !important; border: 1.5px solid var(--ink); }
.btn.solid { background: var(--ink); color: var(--sheet) !important; } .btn.ghost { color: var(--ink) !important; }
.btn.solid:hover { background: var(--stamp); border-color: var(--stamp); }
.fig { font-family: var(--mono); font-size:.7rem; color: var(--muted); margin-top:.5rem; text-transform:uppercase; letter-spacing:.06em; }

/* case file */
.case { position:relative; background: var(--sheet); border:1px solid var(--rule); padding: 1.3rem 1.4rem 1.6rem 1.4rem; transform: rotate(1.2deg);
        box-shadow: 0 1px 0 var(--rule), 6px 8px 0 -2px #e6dfcf, 6px 8px 0 -1px var(--rule); animation: ink .7s .1s ease both; }
.case:before { content:""; position:absolute; top:-12px; left: 42%; width: 70px; height: 24px; background: rgba(200,190,160,.55); transform: rotate(-3deg); }
.case .hd { display:flex; justify-content:space-between; font-family: var(--mono); font-size:.7rem; letter-spacing:.08em; text-transform:uppercase;
            border-bottom:1.5px solid var(--ink); padding-bottom:.45rem; }
.case .ttl { font-family: var(--serif); font-size: 1.5rem; font-weight:700; margin: .7rem 0 .4rem 0; }
.case .row { display:grid; grid-template-columns: 120px 1fr; gap:.6rem; font-size:.84rem; padding:.45rem 0; border-bottom:1px dotted var(--rule); }
.case .row span:first-child { font-family: var(--mono); font-size:.7rem; color: var(--muted); text-transform:uppercase; letter-spacing:.06em; padding-top:.1rem; }
.rx { display:inline-block; height: .95em; background: var(--ink); vertical-align: -2px; animation: redact .9s .4s ease both; }
.stampmark { position:absolute; right: 1.3rem; top: 3.6rem; border: 3px solid var(--stamp); color: var(--stamp); font-family: var(--mono);
             font-weight:600; font-size: .95rem; letter-spacing:.1em; text-transform:uppercase; padding:.35rem .7rem; text-align:center; line-height:1.25;
             transform: rotate(-8deg); opacity:.9; animation: stamp .5s .9s cubic-bezier(.2,.8,.3,1.2) both; mix-blend-mode: multiply;
             box-shadow: inset 0 0 0 2px var(--sheet), inset 0 0 0 3px var(--stamp); }
.stampmark small { display:block; font-size:.76rem; letter-spacing:.12em; }

.flag { width: 20px; height: 14px; box-shadow: 0 0 0 1px rgba(0,0,0,.25); vertical-align: -2px; margin-right: .5rem; filter: saturate(.75); }
.ic { width: 20px; height: 20px; vertical-align: -4px; } .ic-s { width: 12px; height: 12px; vertical-align: -1px; }
.sec { display:grid; grid-template-columns: 70px 1fr; gap: 1rem; margin: 2.8rem 0 1.2rem 0; border-top: 1.5px solid var(--ink); padding-top: .8rem; align-items:baseline; }
.sec .n { font-family: var(--mono); font-size:.8rem; color: var(--stamp); letter-spacing:.08em; }
.sec h2 { margin:0 !important; padding:0 !important; line-height:1 !important; }
.sec p { grid-column: 2; color: var(--muted); margin:.35rem 0 0 0; font-size:.9rem; }

/* verdicts */
.verdict { display:grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 0; border:1.5px solid var(--ink); background: var(--sheet); }
.vcard { padding: 1.1rem 1.2rem 1.3rem 1.2rem; border-left: 1px solid var(--rule); animation: ink .45s ease both; position:relative; min-height: 150px; }
.vcard:first-child { border-left: 0; }
.vcard .h { font-family: var(--serif); font-size:1.4rem; font-weight:600; display:flex; align-items:center; }
.vcard .s { font-size: .86rem; color: var(--ink2); margin-top: .5rem; line-height:1.5; max-width: 92%; }
.tag { display:inline-block; margin-left:auto; font-family: var(--mono); font-size:.76rem; font-weight:600; letter-spacing:.1em; text-transform:uppercase;
       padding:.2rem .5rem; border: 2px solid currentColor; transform: rotate(-6deg); animation: stamp .45s .3s cubic-bezier(.2,.8,.3,1.2) both; }
.t-red { color: var(--stamp); } .t-grey { color: var(--muted); } .t-amber { color: var(--amber); } .t-green { color: var(--green); }

/* deadlines: tickets */
.dl { display:grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: .9rem; }
.dcard { display:grid; grid-template-columns: 84px 1fr; background: var(--sheet); border:1px solid var(--ink); animation: ink .4s ease both; }
.dcard .cal { display:contents; }
.dcard .day { border-right: 2px dashed var(--ink); text-align:center; padding: .7rem .2rem; grid-row: span 2; }
.dcard .day .m { font-family: var(--mono); font-size:.7rem; letter-spacing:.1em; text-transform:uppercase; color: var(--stamp); }
.dcard .day .d { font-family: var(--serif); font-weight:700; font-size: 2.3rem; line-height: 1; }
.dcard .day ~ div { padding: .65rem .8rem 0 .8rem; }
.dcard .time { font-family: var(--mono); font-size:.8rem; } .dcard .cd { font-family: var(--mono); font-size:.76rem; color: var(--muted); text-transform:uppercase; letter-spacing:.06em; }
.dcard .cd.late { color: var(--stamp); font-weight:600; }
.dcard .what { padding: .35rem .8rem .7rem .8rem; font-size:.88rem; font-weight:600; color: var(--ink); }

/* checklist */
.step { display:grid; grid-template-columns: 40px 1fr 210px; gap: 1rem; padding: 1rem 0 1.05rem 0; border-bottom: 1px solid var(--rule); animation: ink .35s ease both; }
.step:first-of-type { border-top: 1px solid var(--rule); }
.step.off { color: var(--muted); } .step.off .t { text-decoration: line-through; text-decoration-color: var(--rule); }
.step .icw { width: 30px; height: 30px; border: 1.5px solid var(--ink); display:flex; align-items:center; justify-content:center; margin-top:.15rem; }
.step .icw svg { display:none; }
.step .icw:after { content:""; width:14px; height:8px; border-left: 2.5px solid transparent; border-bottom: 2.5px solid transparent; }
.step.off .icw { border-style: dashed; border-color: var(--rule); }
.step .t { font-family: var(--serif); font-size:1.2rem; font-weight:600; line-height:1.25; } .step .d { font-size: .9rem; color: var(--ink2); margin-top: .25rem; }
.step .src { margin-top: .55rem; display:flex; flex-wrap:wrap; gap:.35rem .9rem; }
.step .src a { font-family: var(--mono); font-size:.76rem; color: var(--blue); text-decoration: underline; text-underline-offset: 3px; }
.step .src a:before { content:"§ "; color: var(--muted); }
.step .src a:hover { color: var(--stamp); }
.step .due { text-align: right; } .step .due b { display:block; font-family: var(--mono); font-size: .88rem; font-weight:600; color: var(--stamp); }
.step .due span { font-size: .78rem; color: var(--muted); }
.step .why { font-size: .8rem; margin-top:.35rem; font-family: var(--mono); color: var(--muted); }
.banner { border-left: 4px solid var(--stamp); background: var(--sheet); padding: .8rem 1rem; font-size: .9rem; margin-bottom: .9rem; color: var(--ink); border-top:1px solid var(--rule); border-bottom:1px solid var(--rule); border-right:1px solid var(--rule); }
.banner.info { border-left-color: var(--blue); }
.banner a { color: var(--blue); font-weight:600; }

table.mx { width:100%; border-collapse: collapse; background: var(--sheet); border-top:2px solid var(--ink); border-bottom:2px solid var(--ink); font-size:.88rem; }
table.mx th { text-align:left; font-family: var(--mono); font-size:.76rem; font-weight:600; text-transform:uppercase; letter-spacing:.07em; padding:.7rem .8rem; border-bottom:1px solid var(--ink); }
table.mx td { padding:.7rem .8rem; border-bottom:1px solid var(--rule); vertical-align: top; }
table.mx td.na { color:#8a8272; }
.badge { font-family: var(--mono); font-size:.76rem; padding:.05rem .35rem; border:1px solid var(--muted); color:var(--muted); margin-left:.35rem; text-transform:uppercase; letter-spacing:.06em; }

.duty { background: var(--sheet); border:1px solid var(--rule); border-top: 2px solid var(--ink); padding:.9rem 1rem; margin-bottom:.8rem; animation: ink .35s ease both; }
.duty .ref { font-family: var(--mono); font-size:.7rem; color: var(--muted); } .duty .sum { font-family: var(--serif); font-size:1.15rem; font-weight:600; line-height:1.3; margin:.35rem 0 .35rem 0; }
.duty .meta { font-size:.84rem; color: var(--muted); }
.match { font-size:.84rem; margin-top:.6rem; padding:.5rem .7rem; border-left:3px solid var(--rule); background: var(--paper); }
.match.Same { border-left-color: var(--green); } .match.Partial { border-left-color: var(--amber); } .match.gap { border-left-color: var(--stamp); }
.kpi { border-top: 3px solid var(--ink); padding: .8rem 0 0 0; animation: ink .4s ease both; }
.kpi .v { font-family: var(--serif); font-weight:700; font-size:2.8rem; line-height:1; color: var(--ink); }
.kpi .l { font-family: var(--mono); font-size:.76rem; color: var(--muted); text-transform:uppercase; letter-spacing:.06em; margin-top:.35rem; }
[data-testid="stColumn"]:nth-child(1) .kpi .v { color: var(--stamp); }
.panel { background: var(--sheet); border: 1px solid var(--rule); border-top: 3px solid var(--ink); padding: 1.4rem 1.6rem; }
.foot { border-top:3px double var(--ink); margin-top: 3.5rem; padding: .9rem 0 2rem 0; font-family: var(--mono); font-size:.76rem; color: var(--muted); display:flex; justify-content:space-between; text-transform:uppercase; letter-spacing:.05em; }
.foot a { color: var(--muted); }

/* Streamlit widgets */
div[data-testid="stForm"] { background: var(--sheet); border: 1px solid var(--rule) !important; border-top: 3px solid var(--ink) !important; border-radius: 0;
                            padding: 1.5rem 1.6rem 1.3rem 1.6rem; }
div[data-testid="stVerticalBlockBorderWrapper"] { border-radius: 0; }
.stFormSubmitButton button, .stDownloadButton button, .stButton button[kind="primary"] {
    background: var(--ink) !important; color: var(--sheet) !important; border: 1.5px solid var(--ink) !important; border-radius: 0 !important; padding: .75rem 1.3rem !important; }
.stFormSubmitButton button:hover, .stDownloadButton button:hover { background: var(--stamp) !important; border-color: var(--stamp) !important; }
.stFormSubmitButton button p, .stDownloadButton button p { font-family: var(--mono) !important; font-size: .82rem !important; font-weight:600 !important; text-transform: uppercase; letter-spacing:.08em; }
label p, .stRadio label p, .stCheckbox label p { font-size: .9rem !important; }
.stCheckbox [data-testid="stWidgetLabel"] p, .stCheckbox label p { font-family: 'IBM Plex Sans', 'Inter', sans-serif !important; text-transform: none !important;
    letter-spacing: 0 !important; font-size: .9rem !important; color: var(--ink) !important; }
.lbl { font-family: var(--mono); font-size:.76rem; text-transform: uppercase; letter-spacing: .07em; color: var(--ink2); margin-bottom: .45rem; }
[data-testid="stWidgetLabel"] p { font-family: var(--mono) !important; font-size:.76rem !important; text-transform: uppercase; letter-spacing:.07em; color: var(--ink2) !important; font-weight: 500 !important; }
div[data-baseweb="select"] > div, div[data-baseweb="input"] > div, .stNumberInput input, .stDateInput input, .stTimeInput input { border-radius: 0 !important; }
div[data-baseweb="select"] > div, div[data-baseweb="input"] > div { background: #fff !important; border: 1px solid var(--rule) !important; }
span[data-baseweb="tag"] { background: var(--ink) !important; border-radius: 0 !important; }
.stTabs [role="tablist"] { gap: 0; border-bottom: 1.5px solid var(--ink) !important; box-shadow:none !important; }
.stTabs [role="tablist"] > *:not([role="tab"]) { display:none !important; }
.stTabs [role="tab"] { background: transparent !important; border: 1px solid transparent !important; border-bottom: 0 !important; border-radius: 0 !important;
                       padding: .5rem 1rem !important; height:auto !important; margin:0 0 -1.5px 0 !important; }
.stTabs [role="tab"][aria-selected="true"] { background: var(--sheet) !important; border-color: var(--ink) !important; border-bottom: 1.5px solid var(--sheet) !important; }
.stTabs [role="tab"] p { font-family: var(--mono); font-size:.76rem; text-transform: uppercase; letter-spacing:.07em; }
.stTabs [role="tab"][aria-selected="true"] p { color: var(--stamp) !important; }
.stTabs [role="tab"]:after, .stTabs [role="tab"]:before { display:none !important; }
[data-testid="stDataFrame"] { border-top: 2px solid var(--ink); }
</style>
"""


def esc(x) -> str:
    return html.escape(str(x))


def case_file() -> str:
    return ("""<div class="case"><div class="hd"><span>Incident file BM-0417</span><span>Confidential</span></div>
<div class="ttl">Kopi Cloud Pte. Ltd.</div>
<div class="row"><span>Discovered</span><span>Yesterday, 09:30 SGT</span></div>
<div class="row"><span>What leaked</span><span>Names, emails, <i class="rx" style="width:7.5em"></i></span></div>
<div class="row"><span>People</span><span>3,200 customers in SG, MY, IN</span></div>
<div class="row"><span>Cause</span><span>Storage bucket left <i class="rx" style="width:5em"></i></span></div>
<div class="row"><span>Regulators</span><span>PDPC &middot; PDP Commissioner &middot; DPB</span></div>
<div class="row" style="border-bottom:0"><span>Next step</span><span>Notify within the statutory window</span></div>
<div class="stampmark">Notify<small>within 72 hours</small></div></div>""")


def hero(current: str, pages: dict, eyebrow: str, title: str, lead: str, stats=None, small=False, art=False, chips=None) -> str:
    links = "".join(f'<a href="?page={k}" target="_self" class="{"on" if k == current else ""}">{esc(v)}</a>'
                    for k, v in pages.items())
    cta = ""
    if art:
        cta = ('<div class="cta"><a class="btn solid" href="#plan" target="_self">Open a response plan</a>'
               '<a class="btn ghost" href="?page=method" target="_self">Read the method</a></div>')
    left = f'<div><div class="kicker">{esc(eyebrow)}</div><h1>{title}</h1><p class="lead">{esc(lead)}</p>{cta}</div>'
    body = (f'<div class="hero-grid">{left}<div>{case_file()}<div class="fig">Fig. 1: a breach file, as BreachMap reads it</div></div></div>'
            if art else left)
    return (f'<div class="hero {"small" if small else ""}"><div class="nav"><a class="brand" href="?page=respond" target="_self">'
            f'<b>BreachMap</b><small>Breach duties, SG / MY / IN</small></a><div class="nav-links">{links}</div></div>'
            f'<div class="meta-row"><span>Research prototype</span><span>Not legal advice</span><span>Sources: statutes, regulations, regulator guidance</span></div>'
            f'{body}</div>')


def section(n: str, title: str, sub: str = "") -> str:
    return f'<div class="sec"><span class="n">Part {esc(n)}</span><h2>{esc(title)}</h2><p>{esc(sub)}</p></div>'


def footer() -> str:
    return ('<div class="foot"><span>BreachMap is a research prototype, not legal advice. Laws change: always read the linked official source.</span>'
            '<span><a href="?page=label" target="_self">Labelling tool</a></span></div>')
