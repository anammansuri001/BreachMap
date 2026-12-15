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

LOGO = """<svg viewBox="0 0 32 32" width="26" height="26"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6366f1"/><stop offset="1" stop-color="#14b8a6"/></linearGradient></defs><rect width="32" height="32" rx="9" fill="url(#lg)"/>
<path d="M9 22V10l7 4 7-4v12l-7 4z" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"/>
<path d="M16 14v12" stroke="#fff" stroke-width="2"/></svg>"""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');
:root { --ink:#0b1220; --ink2:#1e293b; --muted:#64748b; --line:#e5e7ef; --bg:#f5f6fa; --card:#ffffff;
        --brand:#4f46e5; --brand2:#7c3aed; --teal:#0d9488; --red:#dc2626; --amber:#b45309; --green:#047857;
        --shadow: 0 1px 2px rgba(15,23,42,.04), 0 8px 24px -12px rgba(15,23,42,.12); }
html, body, [class*="css"], .stApp, .stMarkdown, button, input, select, textarea, label { font-family: 'Inter', -apple-system, 'Segoe UI', sans-serif !important; }
.stApp { background: var(--bg); color: var(--ink); }
#MainMenu, footer, header[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stSidebar"], [data-testid="collapsedControl"], [data-testid="stStatusWidget"] { display:none !important; }
.block-container { padding-top: 0 !important; max-width: 1200px; }
h1, h2, h3 { font-family: 'Inter', sans-serif !important; color: var(--ink); letter-spacing: -.025em; }
h2 { font-size: 1.6rem !important; font-weight: 800 !important; margin-top: 1.2rem !important; }
h3 { font-size: 1.1rem !important; font-weight: 700 !important; }
p, li { font-size: .95rem; line-height: 1.6; }
a { color: var(--brand); }
@keyframes up { from { opacity:0; transform: translateY(14px);} to { opacity:1; transform:none; } }
@keyframes glow { 0%,100% { opacity:.55 } 50% { opacity:.9 } }

/* hero */
.hero { position:relative; overflow:hidden; margin: -1.2rem calc(50% - 50vw) 2rem calc(50% - 50vw);
        padding: .2rem calc(50vw - 50%) 3.2rem calc(50vw - 50%); background: #0b1220; color:#fff; }
.hero.small { padding-bottom: 2.2rem; }
.hero:before { content:""; position:absolute; inset:-40% -10% auto auto; width: 720px; height: 720px; border-radius:50%;
               background: radial-gradient(circle, rgba(124,58,237,.55), rgba(124,58,237,0) 62%); animation: glow 8s ease-in-out infinite; }
.hero:after { content:""; position:absolute; left:-12%; bottom:-55%; width: 640px; height: 640px; border-radius:50%;
              background: radial-gradient(circle, rgba(13,148,136,.45), rgba(13,148,136,0) 62%); animation: glow 10s ease-in-out infinite; }
.hero .grid { position:absolute; inset:0; background-image: linear-gradient(rgba(255,255,255,.04) 1px, transparent 1px),
              linear-gradient(90deg, rgba(255,255,255,.04) 1px, transparent 1px); background-size: 44px 44px;
              mask-image: linear-gradient(to bottom, rgba(0,0,0,.9), transparent); }
.hero .in { position:relative; z-index:2; }
.nav { display:flex; align-items:center; justify-content:space-between; padding: 1.1rem 0; }
.brand, .brand:hover { text-decoration:none !important; }
.brand { display:flex; align-items:center; gap:.6rem; font-weight:800; font-size:1.1rem; color:#fff !important; letter-spacing:-.02em; }
.brand small { font-weight:600; font-size:.68rem; color:#c7d2fe; background: rgba(99,102,241,.22); border:1px solid rgba(165,180,252,.35);
               padding:.12rem .5rem; border-radius:999px; letter-spacing:.02em; }
.nav-links { display:flex; gap:.3rem; background: rgba(255,255,255,.06); border:1px solid rgba(255,255,255,.1); padding:.3rem; border-radius: 12px; }
.nav-links a { color:#cbd5e1; text-decoration:none !important; font-size:.86rem; font-weight:600; padding:.45rem .9rem; border-radius: 9px; transition: all .15s; }
.nav-links a:hover { color:#fff; background: rgba(255,255,255,.08); }
.nav-links a.on { color: var(--ink); background:#fff; }
.hero .eyebrow { display:inline-flex; align-items:center; gap:.5rem; color:#a5b4fc; font-size:.78rem; font-weight:700;
                 text-transform:uppercase; letter-spacing:.12em; margin-top: 2.6rem; animation: up .6s ease both; }
.hero .eyebrow i { width:8px; height:8px; border-radius:50%; background:#34d399; box-shadow: 0 0 0 4px rgba(52,211,153,.2); }
.hero h1 { color:#fff !important; font-size: clamp(2.3rem, 4.6vw, 3.9rem) !important; font-weight: 900 !important; line-height:1.04 !important;
           letter-spacing: -.04em !important; max-width: 15ch; margin: .6rem 0 1rem 0 !important; padding:0 !important; animation: up .7s .05s ease both; }
.hero.small h1 { font-size: clamp(1.9rem, 3.2vw, 2.7rem) !important; max-width: none; }
.hero h1 em { font-style: normal; background: linear-gradient(90deg, #a5b4fc, #5eead4); -webkit-background-clip: text; background-clip:text; color: transparent; }
.hero .lead { color:#cbd5e1; font-size: 1.12rem; max-width: 40rem; line-height:1.6; animation: up .7s .12s ease both; }
.stats { display:flex; gap: 2.4rem; margin-top: 2rem; animation: up .7s .2s ease both; flex-wrap: wrap; }
.stats div b { display:block; font-size: 1.9rem; font-weight: 800; letter-spacing:-.03em; color:#fff; }
.stats div span { font-size:.8rem; color:#94a3b8; }

.flag { width: 22px; height: 15px; border-radius: 3px; box-shadow: 0 0 0 1px rgba(0,0,0,.12); vertical-align: -2px; margin-right: .5rem; }
.ic { width: 20px; height: 20px; vertical-align: -4px; } .ic-s { width: 13px; height: 13px; vertical-align: -2px; }
.sec { display:flex; align-items:baseline; gap:.8rem; margin: 2.2rem 0 1rem 0; }
.sec .n { font-size:.75rem; font-weight:800; color: var(--brand); background:#eef2ff; border-radius: 6px; padding:.2rem .5rem; }
.sec h2 { margin:0 !important; padding:0 !important; }
.sec p { color: var(--muted); margin:0; font-size:.9rem; }

/* cards */
.verdict { display:grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 1rem; }
.vcard { background: var(--card); border: 1px solid var(--line); border-radius: 16px; padding: 1.1rem 1.2rem; box-shadow: var(--shadow);
         animation: up .5s ease both; position: relative; overflow:hidden; }
.vcard:nth-child(2) { animation-delay: .08s } .vcard:nth-child(3) { animation-delay: .16s }
.vcard:before { content:""; position:absolute; left:0; top:0; bottom:0; width:4px; background: var(--muted); }
.vcard.red:before { background: var(--red); } .vcard.amber:before { background: #f59e0b; } .vcard.green:before { background: #10b981; } .vcard.grey:before { background:#94a3b8; }
.vcard .h { font-weight: 700; font-size:1.02rem; display:flex; align-items:center; }
.vcard .s { font-size: .86rem; color: var(--muted); margin-top: .5rem; line-height:1.5; }
.tag { display:inline-block; font-size:.7rem; font-weight:700; padding:.2rem .6rem; border-radius: 999px; margin-left:auto; letter-spacing:.02em; }
.t-red { background:#fee2e2; color: var(--red); } .t-grey { background:#f1f5f9; color: var(--muted); }
.t-amber { background:#fef3c7; color: var(--amber); } .t-green { background:#d1fae5; color: var(--green); }

.dl { display:grid; grid-template-columns: repeat(auto-fill, minmax(210px, 1fr)); gap: .9rem; }
.dcard { background: var(--card); border:1px solid var(--line); border-radius: 16px; padding: 1rem; box-shadow: var(--shadow);
         animation: up .5s ease both; transition: transform .15s, box-shadow .15s; }
.dcard:hover { transform: translateY(-3px); box-shadow: 0 14px 30px -14px rgba(79,70,229,.35); }
.dcard .cal { display:flex; align-items:center; gap:.7rem; }
.dcard .day { width: 52px; text-align:center; border-radius: 12px; overflow:hidden; border:1px solid var(--line); }
.dcard .day .m { background: var(--ink); color:#fff; font-size:.66rem; font-weight:700; letter-spacing:.08em; padding:.15rem 0; }
.dcard .day .d { font-size: 1.35rem; font-weight: 800; padding:.15rem 0; }
.dcard .time { font-weight: 700; } .dcard .cd { font-size:.75rem; font-weight:700; color: var(--brand); }
.dcard .cd.late { color: var(--red); }
.dcard .what { font-size:.86rem; margin-top:.7rem; font-weight:600; color: var(--ink2); }

.step { display:grid; grid-template-columns: 44px 1fr 220px; gap: 1rem; background: var(--card); border: 1px solid var(--line);
        border-radius: 16px; padding: 1.1rem 1.2rem; margin-bottom: .7rem; box-shadow: var(--shadow); animation: up .45s ease both; }
.step.off { background: transparent; border-style: dashed; box-shadow:none; color: var(--muted); }
.step .icw { width: 44px; height: 44px; border-radius: 12px; background: linear-gradient(135deg,#eef2ff,#f5f3ff); color: var(--brand);
             display:flex; align-items:center; justify-content:center; }
.step.off .icw { background: #f1f5f9; color: #94a3b8; }
.step .t { font-weight: 700; font-size:1rem; } .step .d { font-size: .88rem; color: var(--muted); margin-top: .2rem; }
.step .src { margin-top: .6rem; display:flex; flex-wrap:wrap; gap:.4rem; }
.step .src a { font-size:.74rem; font-weight:600; text-decoration:none; color: var(--brand); background:#eef2ff; padding:.22rem .55rem; border-radius: 999px; }
.step .src a:hover { background:#e0e7ff; }
.step .due { text-align: right; } .step .due b { display:block; font-size: 1rem; font-weight:800; }
.step .due span { font-size: .78rem; color: var(--muted); }
.step .why { font-size: .8rem; margin-top:.4rem; font-style: italic; }
.banner { border:1px solid #fde68a; background: #fffbeb; padding: .8rem 1rem; border-radius: 12px; font-size: .88rem; margin-bottom: .9rem; color:#78350f; }
.banner.info { border-color:#c7d2fe; background: #eef2ff; color:#3730a3; }

table.mx { width:100%; border-collapse: separate; border-spacing:0; background: var(--card); border:1px solid var(--line); border-radius: 16px; overflow:hidden; font-size:.88rem; box-shadow: var(--shadow); }
table.mx th { text-align:left; font-weight:700; background: #f8fafc; padding:.8rem 1rem; border-bottom:1px solid var(--line); }
table.mx td { padding:.8rem 1rem; border-bottom:1px solid var(--line); vertical-align: top; }
table.mx td.na { color:#94a3b8; }
.badge { font-size:.68rem; font-weight:700; padding:.12rem .5rem; border-radius:999px; background:#f1f5f9; color:var(--muted); margin-left:.35rem; letter-spacing:.02em; }

.duty { background: var(--card); border:1px solid var(--line); border-radius:16px; padding:1rem 1.1rem; margin-bottom:.7rem; box-shadow: var(--shadow); animation: up .45s ease both; }
.duty .ref { font-size:.75rem; color: var(--muted); } .duty .sum { font-weight:700; margin:.3rem 0 .35rem 0; }
.duty .meta { font-size:.82rem; color: var(--muted); }
.match { font-size:.84rem; margin-top:.6rem; padding:.55rem .75rem; border-radius:10px; background:#f8fafc; border-left:3px solid var(--line); }
.match.Same { border-left-color: #10b981; background:#f0fdf4; } .match.Partial { border-left-color: #f59e0b; background:#fffbeb; }
.match.gap { border-left-color: var(--red); background:#fef2f2; }
.kpi { background: var(--card); border:1px solid var(--line); border-radius:16px; padding:1.1rem 1.2rem; box-shadow: var(--shadow); animation: up .5s ease both; }
.kpi .v { font-size:2.1rem; font-weight:900; letter-spacing:-.04em; background: linear-gradient(90deg, var(--brand), var(--brand2));
          -webkit-background-clip:text; background-clip:text; color: transparent; }
.kpi .l { font-size:.8rem; color: var(--muted); font-weight:500; }
.panel { background: var(--card); border: 1px solid var(--line); border-radius: 16px; padding: 1.4rem 1.6rem; box-shadow: var(--shadow); }
.foot { border-top:1px solid var(--line); margin-top: 3.5rem; padding: 1.2rem 0 2rem 0; font-size:.78rem; color: var(--muted); display:flex; justify-content:space-between; }
.foot a { color: var(--muted); }

/* Streamlit widgets */
div[data-testid="stForm"] { background: var(--card); border: 1px solid var(--line) !important; border-radius: 20px; padding: 1.6rem 1.7rem 1.3rem 1.7rem;
                            box-shadow: 0 20px 50px -24px rgba(15,23,42,.25); }
div[data-testid="stVerticalBlockBorderWrapper"] { background: var(--card); border-color: var(--line) !important; border-radius: 16px; }
.stFormSubmitButton button, .stDownloadButton button, .stButton button[kind="primary"] {
    background: linear-gradient(90deg, var(--brand), var(--brand2)) !important; color:#fff !important; border:0 !important;
    border-radius: 12px !important; font-weight:700 !important; padding: .7rem 1.4rem !important; box-shadow: 0 10px 24px -10px rgba(79,70,229,.7);
    transition: transform .15s; }
.stFormSubmitButton button:hover, .stDownloadButton button:hover { transform: translateY(-1px); }
.stFormSubmitButton button p, .stDownloadButton button p { font-size: .95rem !important; font-weight:700 !important; }
label p, .stRadio label p, .stCheckbox label p { font-size: .88rem !important; font-weight: 500; }
[data-testid="stWidgetLabel"] p { font-weight: 600 !important; color: var(--ink2); }
div[data-baseweb="select"] > div, div[data-baseweb="input"] > div, .stNumberInput input, .stDateInput input, .stTimeInput input { border-radius: 10px !important; }
span[data-baseweb="tag"] { background: var(--ink) !important; border-radius: 8px !important; }
.stTabs [role="tablist"] { gap: .45rem; border-bottom: 0 !important; box-shadow:none !important; }
.stTabs [role="tablist"] > *:not([role="tab"]) { display:none !important; }
.stTabs [role="tab"] { background: #fff !important; border:1px solid var(--line) !important; border-radius: 999px !important;
                       padding: .5rem 1.1rem !important; height:auto !important; margin:0 !important; }
.stTabs [role="tab"][aria-selected="true"] { background: var(--ink) !important; border-color: var(--ink) !important; }
.stTabs [role="tab"][aria-selected="true"] p, .stTabs [role="tab"][aria-selected="true"] { color:#fff !important; }
.stTabs [role="tab"] p { font-weight:600; font-size:.88rem; }
.stTabs [role="tab"]:after, .stTabs [role="tab"]:before { display:none !important; }
[data-testid="stDataFrame"] { border-radius: 14px; overflow:hidden; box-shadow: var(--shadow); }
</style>
"""


def esc(x) -> str:
    return html.escape(str(x))


def hero(current: str, pages: dict, eyebrow: str, title: str, lead: str, stats=None, small=False) -> str:
    links = "".join(f'<a href="?page={k}" target="_self" class="{"on" if k == current else ""}">{esc(v)}</a>'
                    for k, v in pages.items())
    st_html = ""
    if stats:
        st_html = '<div class="stats">' + "".join(f"<div><b>{esc(v)}</b><span>{esc(l)}</span></div>" for v, l in stats) + "</div>"
    return (f'<div class="hero {"small" if small else ""}"><div class="grid"></div><div class="in">'
            f'<div class="nav"><a class="brand" href="?page=respond" target="_self">{LOGO}BreachMap<small>RESEARCH PROTOTYPE</small></a>'
            f'<div class="nav-links">{links}</div></div>'
            f'<div class="eyebrow"><i></i>{esc(eyebrow)}</div><h1>{title}</h1><p class="lead">{esc(lead)}</p>{st_html}</div></div>')


def section(n: str, title: str, sub: str = "") -> str:
    return f'<div class="sec"><span class="n">{esc(n)}</span><h2>{esc(title)}</h2><p>{esc(sub)}</p></div>'


def footer() -> str:
    return ('<div class="foot"><span>BreachMap is a research prototype, not legal advice. Laws change: always read the linked official source.</span>'
            '<span><a href="?page=label" target="_self">Labelling tool</a></span></div>')
