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

LOGO = """<svg viewBox="0 0 32 32" width="26" height="26"><rect width="32" height="32" rx="7" fill="#14324f"/>
<path d="M9 22V10l7 4 7-4v12l-7 4z" fill="none" stroke="#e9dcc3" stroke-width="2" stroke-linejoin="round"/>
<path d="M16 14v12" stroke="#e9dcc3" stroke-width="2"/></svg>"""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&display=swap');
:root { --ink:#1b1f24; --muted:#5b6470; --line:#e4e0d8; --bg:#f7f5f0; --card:#ffffff; --navy:#14324f;
        --accent:#1f5f8b; --red:#a4352b; --amber:#8a5a00; --green:#2f6b3f; --sand:#efe8da; }
html, body, [class*="css"], .stApp, .stMarkdown, button, input, select, textarea { font-family: 'Inter', -apple-system, 'Segoe UI', sans-serif; }
.stApp { background: var(--bg); color: var(--ink); }
#MainMenu, footer, header[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stSidebar"], [data-testid="collapsedControl"], [data-testid="stStatusWidget"] { display:none !important; }
.block-container { padding-top: 0 !important; max-width: 1180px; }
h1, h2, h3 { font-family: 'Source Serif 4', Georgia, serif; color: var(--ink); letter-spacing: -.01em; }
h1 { font-size: 2.1rem !important; font-weight: 700 !important; }
h2 { font-size: 1.45rem !important; } h3 { font-size: 1.15rem !important; }
p, li { font-size: .95rem; line-height: 1.55; }
a { color: var(--accent); }

.nav { display:flex; align-items:center; justify-content:space-between; padding: 1rem 0 .9rem 0;
       border-bottom: 1px solid var(--line); margin-bottom: 1.8rem; }
.brand, .brand:hover { text-decoration:none !important; } .brand { display:flex; align-items:center; gap:.6rem; font-weight:700; font-size:1.05rem; color:var(--ink) !important; text-decoration:none; }
.brand small { text-decoration:none; font-weight:500; color:var(--muted); font-size:.78rem; margin-left:.35rem; }
.nav-links a { margin-left: 1.6rem; color: var(--muted); text-decoration:none; font-size:.9rem; font-weight:500;
               padding-bottom:.25rem; border-bottom:2px solid transparent; }
.nav-links a:hover { color: var(--ink); }
.nav-links a.on { color: var(--ink); border-bottom-color: var(--navy); }

.lead { color: var(--muted); font-size: 1.02rem; max-width: 46rem; margin-top: -.4rem; }
.eyebrow { text-transform: uppercase; letter-spacing: .08em; font-size: .72rem; font-weight: 600; color: var(--accent); }
.panel { background: var(--card); border: 1px solid var(--line); border-radius: 10px; padding: 1.1rem 1.25rem; }
.flag { width: 22px; height: 15px; border-radius: 2px; box-shadow: 0 0 0 1px rgba(0,0,0,.12); vertical-align: -2px; margin-right: .45rem; }
.ic { width: 18px; height: 18px; vertical-align: -4px; } .ic-s { width: 13px; height: 13px; vertical-align: -2px; }

.verdict { display:flex; gap: .8rem; flex-wrap: wrap; margin: .4rem 0 1.4rem 0; }
.vcard { flex: 1 1 260px; background: var(--card); border: 1px solid var(--line); border-radius: 10px; padding: .9rem 1rem; }
.vcard .h { font-weight: 600; display:flex; align-items:center; }
.vcard .s { font-size: .85rem; color: var(--muted); margin-top: .3rem; }
.tag { display:inline-block; font-size:.72rem; font-weight:600; padding:.12rem .5rem; border-radius: 4px; margin-left:auto; }
.t-red { background:#f6e3e0; color: var(--red); } .t-grey { background:#eceae5; color: var(--muted); }
.t-amber { background:#f5ead2; color: var(--amber); } .t-green { background:#e3eee5; color: var(--green); }

.tl { border-left: 2px solid var(--line); margin: .3rem 0 1.4rem .5rem; padding-left: 1.2rem; }
.tl-item { position: relative; margin-bottom: .9rem; }
.tl-item:before { content:""; position:absolute; left: -1.62rem; top: .3rem; width: 11px; height: 11px; border-radius: 50%;
                  background: var(--bg); border: 2px solid var(--navy); }
.tl-item.past:before { background: var(--red); border-color: var(--red); }
.tl-when { font-weight: 700; font-size: .92rem; } .tl-when .rel { font-weight: 500; color: var(--muted); margin-left:.4rem; }
.tl-what { font-size: .9rem; }

.step { display:grid; grid-template-columns: 34px 1fr 210px; gap: .9rem; background: var(--card); border: 1px solid var(--line);
        border-radius: 10px; padding: .9rem 1rem; margin-bottom: .55rem; }
.step.off { background: transparent; border-style: dashed; color: var(--muted); }
.step .icw { width: 34px; height: 34px; border-radius: 8px; background: var(--sand); color: var(--navy); display:flex; align-items:center; justify-content:center; }
.step.off .icw { background: #eceae5; color: #9aa0a6; }
.step .t { font-weight: 600; } .step .d { font-size: .88rem; color: var(--muted); margin-top: .15rem; }
.step .src { font-size: .78rem; margin-top: .45rem; } .step .src a { margin-right: .8rem; text-decoration:none; }
.step .due { text-align: right; } .step .due b { display:block; font-size: .95rem; }
.step .due span { font-size: .78rem; color: var(--muted); }
.step .why { font-size: .8rem; margin-top:.35rem; font-style: italic; }
.banner { border-left: 3px solid var(--amber); background: #fbf5e8; padding: .7rem .9rem; border-radius: 0 8px 8px 0; font-size: .88rem; margin-bottom: .8rem; }
.banner.info { border-left-color: var(--accent); background: #edf3f8; }

table.mx { width:100%; border-collapse: collapse; background: var(--card); border:1px solid var(--line); border-radius: 10px; overflow:hidden; font-size:.88rem; }
table.mx th { text-align:left; font-weight:600; background: #f1eee7; padding:.6rem .8rem; border-bottom:1px solid var(--line); }
table.mx td { padding:.6rem .8rem; border-bottom:1px solid var(--line); vertical-align: top; }
table.mx td.na { color:#9aa0a6; }
.badge { font-size:.7rem; font-weight:600; padding:.08rem .4rem; border-radius:4px; background:#eceae5; color:var(--muted); margin-left:.3rem; }

.duty { background: var(--card); border:1px solid var(--line); border-radius:10px; padding:.85rem 1rem; margin-bottom:.55rem; }
.duty .ref { font-size:.76rem; color: var(--muted); } .duty .sum { font-weight:600; margin:.2rem 0 .3rem 0; }
.duty .meta { font-size:.82rem; color: var(--muted); }
.match { font-size:.84rem; margin-top:.5rem; padding:.45rem .65rem; border-radius:6px; background:#f4f2ed; border-left:3px solid var(--line); }
.match.Same { border-left-color: var(--green); } .match.Partial { border-left-color: #c49a3a; } .match.gap { border-left-color: var(--red); background:#faf0ee; }
.kpi { background: var(--card); border:1px solid var(--line); border-radius:10px; padding:.9rem 1rem; }
.kpi .v { font-family:'Source Serif 4', Georgia, serif; font-size:1.7rem; font-weight:700; }
.kpi .l { font-size:.8rem; color: var(--muted); }
.foot { border-top:1px solid var(--line); margin-top: 3rem; padding: 1rem 0 2rem 0; font-size:.78rem; color: var(--muted); display:flex; justify-content:space-between; }
.foot a { color: var(--muted); }

/* Streamlit widgets */
div[data-testid="stForm"], div[data-testid="stVerticalBlockBorderWrapper"] { background: var(--card); border-color: var(--line) !important; border-radius: 10px; }
.stButton button, .stDownloadButton button { border-radius: 6px; border: 1px solid var(--navy); font-weight:600; }
.stButton button[kind="primary"], .stDownloadButton button { background: var(--navy); color: #fff; }
label, .stRadio label p, .stCheckbox label p { font-size: .88rem !important; }
[data-testid="stExpander"] { background: var(--card); border: 1px solid var(--line); border-radius: 10px; }
</style>
"""


def esc(x) -> str:
    return html.escape(str(x))


def navbar(current: str, pages: dict) -> str:
    links = "".join(f'<a href="?page={k}" target="_self" class="{"on" if k == current else ""}">{esc(v)}</a>'
                    for k, v in pages.items())
    return (f'<div class="nav"><a class="brand" href="?page=respond" target="_self">{LOGO}BreachMap'
            f'<small>Research prototype</small></a><div class="nav-links">{links}</div></div>')


def footer() -> str:
    return ('<div class="foot"><span>BreachMap is a research prototype, not legal advice. Laws change: always read the linked official source.</span>'
            '<span><a href="?page=label" target="_self">Labelling tool</a></span></div>')
