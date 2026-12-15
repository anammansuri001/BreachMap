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

LOGO = """<svg viewBox="0 0 36 36" width="34" height="34"><rect x="2" y="2" width="32" height="32" rx="10" fill="#ffc145"/>
<path d="M10 25V12l8 4.5 8-4.5v13l-8 4.5z" fill="#f2603f" stroke="#13203a" stroke-width="2.4" stroke-linejoin="round"/>
<path d="M18 16.5v13" stroke="#13203a" stroke-width="2.4"/></svg>"""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&family=Inter:wght@400;500;600;700&display=swap');
:root { --ink:#13203a; --ink2:#24324d; --muted:#5f6b7f; --line:#e6ddcf; --bg:#f6f1e8; --card:#fffdf8;
        --coral:#f2603f; --sun:#ffc145; --mint:#a9d8c0; --sky:#bcd4e6; --peach:#f6c9a8; --plum:#3b2f63;
        --red:#d9432a; --amber:#a86a00; --green:#2f7a55; --brand:#13203a; }
html, body, [class*="css"], .stApp, .stMarkdown, button, input, select, textarea, label { font-family: 'Inter', -apple-system, 'Segoe UI', sans-serif !important; }
.stApp { background: var(--bg); color: var(--ink); }
#MainMenu, footer, header[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stSidebar"], [data-testid="collapsedControl"], [data-testid="stStatusWidget"] { display:none !important; }
.block-container { padding-top: 0 !important; max-width: 1220px; }
h1, h2, h3, .disp { font-family: 'Bricolage Grotesque', 'Inter Display', 'Inter', sans-serif !important; color: var(--ink); letter-spacing: -.03em; }
h2 { font-size: 1.85rem !important; font-weight: 800 !important; }
h3 { font-size: 1.2rem !important; font-weight: 700 !important; }
p, li { font-size: .95rem; line-height: 1.6; }
a { color: var(--ink); }
@keyframes up { from { opacity:0; transform: translateY(12px);} to { opacity:1; transform:none; } }
@keyframes bob { 0%,100% { transform: translateY(0) } 50% { transform: translateY(-6px) } }
@keyframes blink { 0%,60%,100% { opacity:1 } 30% { opacity:.25 } }
@keyframes tick { from { transform: rotate(0) } to { transform: rotate(360deg) } }

/* hero */
.hero { position:relative; margin: -1.2rem calc(50% - 50vw) 2.4rem calc(50% - 50vw);
        padding: .2rem calc(50vw - 50%) 3.4rem calc(50vw - 50%); background: var(--ink); color:#fff; }
.hero.small { padding-bottom: 2.4rem; }
.nav { display:flex; align-items:center; justify-content:space-between; padding: 1.2rem 0; }
.brand, .brand:hover { text-decoration:none !important; }
.brand { display:flex; align-items:center; gap:.6rem; font-family:'Bricolage Grotesque','Inter Display',sans-serif; font-weight:800;
         font-size:1.55rem; color:#fff6e8 !important; letter-spacing:-.04em; }
.brand small { font-family:'Inter',sans-serif; font-weight:700; font-size:.66rem; color: var(--ink); background: var(--mint);
               padding:.2rem .6rem; border-radius:999px; letter-spacing:.06em; }
.nav-links { display:flex; gap:.5rem; align-items:center; }
.nav-links a { color:#fff6e8; text-decoration:none !important; font-size:.95rem; font-weight:700; padding:.6rem 1.1rem;
               border-radius: 999px; border:2px solid transparent; transition: all .15s; }
.nav-links a:hover { border-color: rgba(255,246,232,.35); }
.nav-links a.on { color: var(--ink); background: var(--sun); }
.hero-grid { display:grid; grid-template-columns: 1.05fr .95fr; gap: 3rem; align-items:center; margin-top: 1.8rem; }
.chips { display:flex; gap:.55rem; flex-wrap:wrap; animation: up .5s ease both; }
.chip { display:inline-flex; align-items:center; gap:.5rem; border:2px solid rgba(255,246,232,.22); color:#fff6e8; font-weight:700;
        font-size:.88rem; padding:.45rem .95rem; border-radius:999px; }
.chip i { width:11px; height:11px; border-radius:3px; display:inline-block; }
.hero h1 { color:#fff6e8 !important; font-size: clamp(2.8rem, 5.6vw, 5rem) !important; font-weight: 800 !important; line-height:.98 !important;
           letter-spacing: -.055em !important; margin: 1.3rem 0 1.3rem 0 !important; padding:0 !important; animation: up .6s .05s ease both; }
.hero.small h1 { font-size: clamp(2.2rem, 4vw, 3.4rem) !important; margin-top: 1.4rem !important; }
.hero h1 em { font-style: normal; background: var(--coral); color: var(--ink); padding: 0 .14em .04em .14em; border-radius: 10px;
              display:inline-block; transform: rotate(-1.5deg); }
.hero h1 em.sun { background: var(--sun); }
.hero .lead { color:#d9d3c7; font-size: 1.18rem; max-width: 36rem; line-height:1.55; animation: up .6s .12s ease both; }
.cta { display:flex; gap:.8rem; margin-top: 1.8rem; flex-wrap:wrap; animation: up .6s .18s ease both; }
.btn { display:inline-flex; align-items:center; gap:.5rem; font-weight:800; font-size:1.02rem; padding: .85rem 1.5rem; border-radius:999px;
       text-decoration:none !important; border: 2px solid var(--sun); }
.btn.solid { background: var(--sun); color: var(--ink) !important; } .btn.ghost { color:#fff6e8 !important; border-color: rgba(255,246,232,.35); }
.art { border-radius: 28px; overflow:hidden; background: var(--peach); border: 3px solid #fff6e8; animation: up .7s .1s ease both; }
.art svg { display:block; width:100%; height:auto; }
.art .bob { animation: bob 3.2s ease-in-out infinite; transform-box: fill-box; }
.art .bob2 { animation: bob 4s .6s ease-in-out infinite; transform-box: fill-box; }
.art .led { animation: blink 1.2s steps(2) infinite; }
.art .hand { transform-origin: 380px 128px; animation: tick 6s linear infinite; }

.flag { width: 22px; height: 15px; border-radius: 3px; box-shadow: 0 0 0 1px rgba(0,0,0,.15); vertical-align: -2px; margin-right: .5rem; }
.ic { width: 22px; height: 22px; vertical-align: -5px; } .ic-s { width: 13px; height: 13px; vertical-align: -2px; }
.sec { display:flex; align-items:center; gap:.9rem; margin: 2.6rem 0 1.1rem 0; flex-wrap:wrap; }
.sec .n { font-family:'Bricolage Grotesque','Inter Display',sans-serif; font-size:1.05rem; font-weight:800; color: var(--ink);
          background: var(--sun); border-radius: 12px; width:42px; height:42px; display:flex; align-items:center; justify-content:center; transform: rotate(-4deg); }
.sec:nth-of-type(2n) .n { background: var(--mint); }
.sec h2 { margin:0 !important; padding:0 !important; }
.sec p { color: var(--muted); margin:0; font-size:.95rem; }

/* cards */
.verdict { display:grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1rem; }
.vcard { background: var(--card); border: 2px solid var(--ink); border-radius: 20px; padding: 1.15rem 1.25rem; box-shadow: 5px 5px 0 var(--ink);
         animation: up .45s ease both; }
.vcard:nth-child(2) { animation-delay: .07s } .vcard:nth-child(3) { animation-delay: .14s }
.vcard .h { font-weight: 800; font-size:1.1rem; display:flex; align-items:center; font-family:'Bricolage Grotesque','Inter Display',sans-serif; }
.vcard .s { font-size: .88rem; color: var(--muted); margin-top: .55rem; line-height:1.5; }
.tag { display:inline-block; font-family:'Inter',sans-serif; font-size:.72rem; font-weight:800; padding:.28rem .7rem; border-radius: 999px; margin-left:auto; letter-spacing:.02em; }
.t-red { background: var(--coral); color: var(--ink); } .t-grey { background: #e9e3d8; color: var(--ink); }
.t-amber { background: var(--sun); color: var(--ink); } .t-green { background: var(--mint); color: var(--ink); }

.dl { display:grid; grid-template-columns: repeat(auto-fill, minmax(215px, 1fr)); gap: 1rem; }
.dcard { background: var(--card); border:2px solid var(--ink); border-radius: 20px; padding: 1rem; animation: up .45s ease both;
         transition: transform .15s, box-shadow .15s; box-shadow: 4px 4px 0 var(--ink); }
.dcard:hover { transform: translate(-2px,-2px); box-shadow: 6px 6px 0 var(--ink); }
.dcard .cal { display:flex; align-items:center; gap:.75rem; }
.dcard .day { width: 56px; text-align:center; border-radius: 14px; overflow:hidden; border:2px solid var(--ink); background:#fff; }
.dcard .day .m { background: var(--coral); color: var(--ink); font-size:.68rem; font-weight:800; letter-spacing:.08em; padding:.18rem 0; text-transform:uppercase; }
.dcard:nth-child(3n+2) .day .m { background: var(--sun); } .dcard:nth-child(3n+3) .day .m { background: var(--mint); }
.dcard .day .d { font-family:'Bricolage Grotesque','Inter Display',sans-serif; font-size: 1.55rem; font-weight: 800; padding:.1rem 0; }
.dcard .time { font-weight: 800; } .dcard .cd { display:inline-block; font-size:.72rem; font-weight:800; color: var(--ink); background:#efe8db; border-radius:999px; padding:.1rem .5rem; margin-top:.2rem; }
.dcard .cd.late { background: var(--coral); }
.dcard .what { font-size:.88rem; margin-top:.75rem; font-weight:700; color: var(--ink2); }

.step { display:grid; grid-template-columns: 48px 1fr 220px; gap: 1rem; background: var(--card); border: 2px solid var(--line);
        border-radius: 20px; padding: 1.1rem 1.25rem; margin-bottom: .75rem; animation: up .4s ease both; }
.step.off { background: transparent; border-style: dashed; color: var(--muted); }
.step .icw { width: 48px; height: 48px; border-radius: 14px; background: var(--sun); color: var(--ink); display:flex; align-items:center; justify-content:center; border:2px solid var(--ink); }
.step:nth-child(3n+2) .icw { background: var(--mint); } .step:nth-child(3n) .icw { background: var(--peach); }
.step.off .icw { background: #ece6db; color: #9a9384; border-color:#cfc6b6; }
.step .t { font-weight: 800; font-size:1.05rem; font-family:'Bricolage Grotesque','Inter Display',sans-serif; } .step .d { font-size: .9rem; color: var(--muted); margin-top: .2rem; }
.step .src { margin-top: .65rem; display:flex; flex-wrap:wrap; gap:.4rem; }
.step .src a { font-size:.76rem; font-weight:700; text-decoration:none; color: var(--ink); background: #fff; border:2px solid var(--ink); padding:.22rem .65rem; border-radius: 999px; }
.step .src a:hover { background: var(--sun); }
.step .due { text-align: right; } .step .due b { display:block; font-size: 1.05rem; font-weight:800; }
.step .due span { font-size: .8rem; color: var(--muted); }
.step .why { font-size: .82rem; margin-top:.4rem; font-style: italic; }
.banner { border:2px solid var(--ink); background: var(--sun); padding: .85rem 1.1rem; border-radius: 16px; font-size: .92rem; margin-bottom: .9rem; color: var(--ink); }
.banner.info { background: var(--mint); }
.banner a { color: var(--ink); font-weight:700; }

table.mx { width:100%; border-collapse: separate; border-spacing:0; background: var(--card); border:2px solid var(--ink); border-radius: 20px; overflow:hidden; font-size:.9rem; }
table.mx th { text-align:left; font-weight:800; background: var(--peach); padding:.85rem 1rem; border-bottom:2px solid var(--ink); }
table.mx td { padding:.8rem 1rem; border-bottom:1px solid var(--line); vertical-align: top; }
table.mx td.na { color:#a39b8c; }
.badge { font-size:.68rem; font-weight:800; padding:.14rem .55rem; border-radius:999px; background:#ece6db; color:var(--ink); margin-left:.35rem; letter-spacing:.02em; }

.duty { background: var(--card); border:2px solid var(--line); border-radius:20px; padding:1rem 1.15rem; margin-bottom:.75rem; animation: up .4s ease both; }
.duty .ref { font-size:.76rem; color: var(--muted); } .duty .sum { font-weight:800; margin:.3rem 0 .35rem 0; font-family:'Bricolage Grotesque','Inter Display',sans-serif; font-size:1.05rem; }
.duty .meta { font-size:.84rem; color: var(--muted); } .duty a { font-weight:700; }
.match { font-size:.85rem; margin-top:.6rem; padding:.6rem .8rem; border-radius:14px; background:#f1ebe0; }
.match.Same { background: #dcefe4; } .match.Partial { background: #fdeecb; } .match.gap { background: #fbd9cf; }
.kpi { background: var(--card); border:2px solid var(--ink); border-radius:20px; padding:1.1rem 1.25rem; box-shadow: 4px 4px 0 var(--ink); animation: up .45s ease both; }
.kpi .v { font-family:'Bricolage Grotesque','Inter Display',sans-serif; font-size:2.4rem; font-weight:800; letter-spacing:-.05em; color: var(--ink); }
.kpi .l { font-size:.82rem; color: var(--muted); font-weight:600; }
[data-testid="stColumn"]:nth-child(1) .kpi { background: var(--sun); } [data-testid="stColumn"]:nth-child(2) .kpi { background: var(--mint); }
[data-testid="stColumn"]:nth-child(3) .kpi { background: var(--peach); } [data-testid="stColumn"]:nth-child(4) .kpi { background: var(--card); }
.panel { background: var(--card); border: 2px solid var(--ink); border-radius: 22px; padding: 1.5rem 1.7rem; box-shadow: 5px 5px 0 var(--ink); }
.foot { border-top:2px solid var(--line); margin-top: 3.5rem; padding: 1.2rem 0 2rem 0; font-size:.8rem; color: var(--muted); display:flex; justify-content:space-between; }
.foot a { color: var(--muted); }

/* Streamlit widgets */
div[data-testid="stForm"] { background: var(--card); border: 2px solid var(--ink) !important; border-radius: 26px; padding: 1.7rem 1.8rem 1.4rem 1.8rem;
                            box-shadow: 7px 7px 0 var(--ink); }
div[data-testid="stVerticalBlockBorderWrapper"] { background: var(--card); border-color: var(--line) !important; border-radius: 20px; }
.stFormSubmitButton button, .stDownloadButton button, .stButton button[kind="primary"] {
    background: var(--sun) !important; color: var(--ink) !important; border: 2px solid var(--ink) !important;
    border-radius: 999px !important; padding: .75rem 1.6rem !important; box-shadow: 3px 3px 0 var(--ink); transition: transform .12s, box-shadow .12s; }
.stFormSubmitButton button:hover, .stDownloadButton button:hover { transform: translate(-1px,-1px); box-shadow: 5px 5px 0 var(--ink); }
.stFormSubmitButton button p, .stDownloadButton button p { font-size: 1rem !important; font-weight:800 !important; }
label p, .stRadio label p, .stCheckbox label p { font-size: .9rem !important; font-weight: 500; }
[data-testid="stWidgetLabel"] p { font-weight: 700 !important; color: var(--ink); }
div[data-baseweb="select"] > div, div[data-baseweb="input"] > div, .stNumberInput input, .stDateInput input, .stTimeInput input { border-radius: 14px !important; }
span[data-baseweb="tag"] { background: var(--ink) !important; border-radius: 999px !important; }
.stTabs [role="tablist"] { gap: .5rem; border-bottom: 0 !important; box-shadow:none !important; }
.stTabs [role="tablist"] > *:not([role="tab"]) { display:none !important; }
.stTabs [role="tab"] { background: var(--card) !important; border:2px solid var(--ink) !important; border-radius: 999px !important;
                       padding: .5rem 1.15rem !important; height:auto !important; margin:0 !important; }
.stTabs [role="tab"][aria-selected="true"] { background: var(--ink) !important; }
.stTabs [role="tab"][aria-selected="true"] p, .stTabs [role="tab"][aria-selected="true"] { color:#fff6e8 !important; }
.stTabs [role="tab"] p { font-weight:700; font-size:.9rem; }
.stTabs [role="tab"]:after, .stTabs [role="tab"]:before { display:none !important; }
[data-testid="stDataFrame"] { border-radius: 16px; overflow:hidden; border:2px solid var(--line); }
</style>
"""


def esc(x) -> str:
    return html.escape(str(x))


CHIP = {"SG": "#f2603f", "MY": "#ffc145", "IN": "#a9d8c0"}

ART = """<svg viewBox="0 0 520 392" xmlns="http://www.w3.org/2000/svg">
<rect width="520" height="440" fill="#f6c9a8"/>
<circle cx="440" cy="70" r="120" fill="#f9d7bd"/>
<rect x="0" y="352" width="520" height="88" fill="#13203a"/>
<rect x="0" y="352" width="520" height="10" fill="#24324d"/>
<!-- desk -->
<rect x="40" y="318" width="300" height="34" rx="6" fill="#3b2f63"/>
<!-- server rack -->
<g>
<rect x="70" y="92" width="150" height="226" rx="14" fill="#bcd4e6" stroke="#13203a" stroke-width="4"/>
<rect x="88" y="112" width="114" height="40" rx="7" fill="#fffdf8" stroke="#13203a" stroke-width="3"/>
<rect x="88" y="162" width="114" height="40" rx="7" fill="#fffdf8" stroke="#13203a" stroke-width="3"/>
<rect x="88" y="212" width="114" height="40" rx="7" fill="#f2603f" stroke="#13203a" stroke-width="3"/>
<rect x="88" y="262" width="114" height="40" rx="7" fill="#fffdf8" stroke="#13203a" stroke-width="3"/>
<circle cx="104" cy="132" r="5" fill="#2f7a55"/><circle cx="104" cy="182" r="5" fill="#2f7a55"/>
<circle class="led" cx="104" cy="232" r="6" fill="#ffc145" stroke="#13203a" stroke-width="2"/><circle cx="104" cy="282" r="5" fill="#2f7a55"/>
<g stroke="#13203a" stroke-width="3" stroke-linecap="round"><path d="M122 132h60M122 182h60M122 282h60"/><path d="M122 232h22M156 226l10 12M166 226l-10 12"/></g>
</g>
<!-- leaking records -->
<g class="bob"><rect x="232" y="176" width="64" height="44" rx="8" fill="#fffdf8" stroke="#13203a" stroke-width="3" transform="rotate(-10 264 198)"/>
<path d="M244 192h26M244 202h38M244 212h20" stroke="#13203a" stroke-width="3" stroke-linecap="round" transform="rotate(-10 264 198)"/></g>
<g class="bob2"><rect x="250" y="112" width="56" height="40" rx="8" fill="#a9d8c0" stroke="#13203a" stroke-width="3" transform="rotate(12 278 132)"/>
<circle cx="266" cy="128" r="6" fill="#13203a" transform="rotate(12 278 132)"/><path d="M278 126h18M278 136h12" stroke="#13203a" stroke-width="3" stroke-linecap="round" transform="rotate(12 278 132)"/></g>
<g class="bob"><rect x="300" y="236" width="52" height="36" rx="8" fill="#ffc145" stroke="#13203a" stroke-width="3" transform="rotate(-4 326 254)"/>
<path d="M312 250h28M312 260h16" stroke="#13203a" stroke-width="3" stroke-linecap="round"/></g>
<!-- clock -->
<g><circle cx="380" cy="128" r="62" fill="#fffdf8" stroke="#13203a" stroke-width="5"/>
<circle cx="380" cy="128" r="50" fill="none" stroke="#f2603f" stroke-width="12" stroke-dasharray="230 400" transform="rotate(-90 380 128)"/>
<path d="M380 128V92" stroke="#13203a" stroke-width="6" stroke-linecap="round"/>
<path class="hand" d="M380 128h30" stroke="#13203a" stroke-width="4" stroke-linecap="round"/>
<circle cx="380" cy="128" r="7" fill="#13203a"/>
<rect x="356" y="56" width="48" height="12" rx="6" fill="#13203a"/></g>
<!-- checklist clipboard -->
<g><rect x="372" y="214" width="112" height="138" rx="12" fill="#fffdf8" stroke="#13203a" stroke-width="4"/>
<rect x="402" y="204" width="52" height="20" rx="8" fill="#3b2f63"/>
<g stroke="#13203a" stroke-width="4" stroke-linecap="round" fill="none"><path d="M390 252l7 7 12-14"/><path d="M390 290l7 7 12-14"/></g>
<rect x="390" y="320" width="18" height="18" rx="4" fill="none" stroke="#13203a" stroke-width="4"/>
<path d="M420 254h46M420 292h40M420 330h34" stroke="#13203a" stroke-width="4" stroke-linecap="round"/></g>
<!-- plant -->
<rect x="20" y="276" width="34" height="42" rx="6" fill="#f2603f" stroke="#13203a" stroke-width="3"/>
<ellipse cx="30" cy="262" rx="14" ry="22" fill="#2f7a55"/><ellipse cx="48" cy="258" rx="12" ry="26" fill="#a9d8c0" stroke="#13203a" stroke-width="2"/>
<!-- callout -->
<g><rect x="208" y="30" width="138" height="40" rx="20" fill="#fffdf8" stroke="#13203a" stroke-width="3"/>
<text x="277" y="56" text-anchor="middle" font-family="Bricolage Grotesque, Inter, sans-serif" font-weight="800" font-size="17" fill="#13203a">72 hours left &#8594;</text></g>
</svg>"""


def hero(current: str, pages: dict, eyebrow: str, title: str, lead: str, stats=None, small=False, art=False, chips=None) -> str:
    links = "".join(f'<a href="?page={k}" target="_self" class="{"on" if k == current else ""}">{esc(v)}</a>'
                    for k, v in pages.items())
    chip_html = ""
    if chips:
        chip_html = '<div class="chips">' + "".join(f'<span class="chip"><i style="background:{c}"></i>{esc(t)}</span>'
                                                    for t, c in chips) + "</div>"
    else:
        chip_html = f'<div class="chips"><span class="chip"><i style="background:#ffc145"></i>{esc(eyebrow)}</span></div>'
    cta = ""
    if art:
        cta = ('<div class="cta"><a class="btn solid" href="#plan" target="_self">Build my plan &#8594;</a>'
               '<a class="btn ghost" href="?page=method" target="_self">How it works</a></div>')
    left = f'<div>{chip_html}<h1>{title}</h1><p class="lead">{esc(lead)}</p>{cta}</div>'
    body = (f'<div class="hero-grid">{left}<div class="art">{ART}</div></div>' if art else left)
    return (f'<div class="hero {"small" if small else ""}"><div class="nav"><a class="brand" href="?page=respond" target="_self">'
            f'{LOGO}breachmap<small>PROTOTYPE</small></a><div class="nav-links">{links}</div></div>{body}</div>')


def section(n: str, title: str, sub: str = "") -> str:
    return f'<div class="sec"><span class="n">{esc(n)}</span><h2>{esc(title)}</h2><p>{esc(sub)}</p></div>'


def footer() -> str:
    return ('<div class="foot"><span>BreachMap is a research prototype, not legal advice. Laws change: always read the linked official source.</span>'
            '<span><a href="?page=label" target="_self">Labelling tool</a></span></div>')
