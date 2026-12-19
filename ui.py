import streamlit as st
import html
CSS = '''<style>
.block-container{max-width:1250px;padding-top:2.3rem;padding-bottom:4rem}
[data-testid="stSidebar"]{background:#102A43;}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"], [data-testid="stSidebar"] label, [data-testid="stSidebar"] p{color:#F4FAFF!important}
[data-testid="stSidebar"] [role="radiogroup"]{gap:.48rem}
[data-testid="stSidebar"] [role="radio"]{color:#fff}
[data-testid="stSidebar"] hr{border-color:#36566b}
[data-testid="stMetric"]{background:white;border:1px solid #dce6ed;border-radius:14px;padding:18px;}
[data-testid="stVerticalBlockBorderWrapper"]{border-radius:15px!important;}
.hero{position:relative;overflow:hidden;background:linear-gradient(125deg,#102A43 0%,#164E63 65%,#007C78 100%);color:white;border-radius:21px;padding:2rem 2.3rem;margin:0 0 1.3rem;}
.hero h1,.hero h2{color:white!important;margin:0 0 .55rem;font-size:clamp(1.65rem,4vw,2.7rem);line-height:1.14;letter-spacing:-.04em;max-width:82%}
.hero p{color:#d7f2ee;max-width:77%;font-size:1rem;margin:0;line-height:1.55}
.hero .kicker{font-size:.7rem;color:#a7f3df;letter-spacing:.17em;text-transform:uppercase;font-weight:700;margin:0 0 12px;}
.hero svg{position:absolute;right:0;top:0;height:100%;width:40%;opacity:.26;pointer-events:none;}
.brand{font-size:1.45rem;font-weight:800;letter-spacing:-.05em;color:#fff;line-height:1.15;}
.brand small{font-size:.62rem;color:#9de4d8;letter-spacing:.13em;text-transform:uppercase;font-weight:600;}
.kicker2{color:#007C78;font-size:.72rem;font-weight:750;letter-spacing:.15em;text-transform:uppercase;}
.module-tag{display:inline-block;color:#006a68;background:#dff2ef;padding:4px 9px;border-radius:6px;font-size:.72rem;font-weight:700;}
[data-testid="stMarkdownContainer"] h3{letter-spacing:-.02em}
@media(max-width:700px){.hero{padding:1.4rem}.hero p,.hero h1,.hero h2{max-width:100%}.hero svg{opacity:.12}.block-container{padding-top:1.5rem}}
</style>'''

def hero(title,subtitle,kicker='CHEMBIO GUIDE / LEARNING PLATFORM'):
    st.markdown(f'''<div class="hero"><svg viewBox="0 0 300 200" fill="none" aria-hidden="true"><g stroke="#a7f3df" stroke-width="1.4"><path d="M100 15 L155 46 L155 108 L100 139 L45 108 L45 46 Z M155 46 L210 15 L265 46 L265 108 L210 139 L155 108 M210 139 L210 200 M45 46 L0 15"/><circle cx="100" cy="15" r="8"/><circle cx="155" cy="108" r="8"/><circle cx="210" cy="139" r="8"/><circle cx="265" cy="46" r="8"/></g></svg><div class="kicker">{html.escape(kicker)}</div><h1>{html.escape(title)}</h1><p>{html.escape(subtitle)}</p></div>''',unsafe_allow_html=True)

def section(title, detail=None):
    st.subheader(title)
    if detail: st.caption(detail)

def bullets(items):
    if items:
        for x in items: st.markdown('• '+str(x))
    else: st.caption('Belum tercantum pada materi sumber.')
