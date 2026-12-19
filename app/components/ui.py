"""Komponen bersama + design system WasteWise (CSS terpusat di sini)."""
import re
import plotly.express as px
import streamlit as st
from data_access import sumber_data

TIDAK_ADA = "tidak ada di data SIPSN"
TANGGAL_AKSES = "[isi tanggal akses]"   # TODO: isi sesuai docs/sumber_data.md
NAVY, BIRU, SOFT = "#202B46", "#4169A8", "#8DA9D2"
ORANYE, PEACH, LAV, TEAL = "#F1A77F", "#F5D8BC", "#A88BC4", "#6D9B9B"
ABU, TEKS2, BORDER = "#B9BDC7", "#7B8190", "#E8E5DF"
SKALA = [[0, "#E6EEF8"], [0.5, SOFT], [1, "#2F4E9A"]]
PALET = [BIRU, ORANYE, LAV, TEAL, SOFT, PEACH]
AKSEN = {"cobalt": (BIRU, "#DCE6F4"), "apricot": (ORANYE, "#FBE6D6"),
         "lavender": (LAV, "#E9E0F2"), "teal": (TEAL, "#DDEBEB")}
JENIS = ["Sisa Makanan", "Kayu Ranting", "Kertas/Karton", "Plastik", "Logam",
         "Kain", "Karet/Kulit", "Kaca", "Lainnya"]
NAV = [("Beranda.py", "Beranda", ":material/home:"),
       ("pages/1_Peringkat.py", "Peringkat", ":material/emoji_events:"),
       ("pages/2_Rapor_Kota_Saya.py", "Rapor Kota Saya", ":material/location_on:"),
       ("pages/3_Kualitas_Data.py", "Kualitas Data", ":material/verified_user:"),
       ("pages/4_Tren.py", "Tren", ":material/trending_up:"),
       ("pages/5_Tipologi.py", "Tipologi", ":material/widgets:"),
       ("pages/6_Skenario.py", "Skenario", ":material/tune:")]

px.defaults.template = "plotly_white"
px.defaults.color_discrete_sequence = PALET

LOGO = f"""<svg width="64" height="52" viewBox="0 0 64 52"><path d="M6 30C6 12 20 4 36 4c0 18-10 28-30 26z" fill="{NAVY}"/>
<path d="M18 36C18 20 30 12 44 14c0 16-8 26-26 22z" fill="{BIRU}" opacity=".9"/>
<path d="M30 40C32 26 42 18 56 22c-2 14-12 22-26 18z" fill="{ORANYE}" opacity=".9"/></svg>"""
DEKOR = f"""<svg class="ww-deco" width="360" height="190" viewBox="0 0 360 190">
<path d="M10 190C30 80 110 10 210 4c10 90-60 170-200 186z" fill="{SOFT}" opacity=".55"/>
<path d="M120 190C140 90 220 20 350 30c-20 90-90 160-230 160z" fill="{ORANYE}" opacity=".45"/></svg>"""

CSS = f"""<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap');
html,body,.stApp,[data-testid="stMarkdownContainer"]{{font-family:Inter,sans-serif;color:{NAVY}}}
.stApp{{background:#F7F6F2}}
h1,h2,h3,.ww-h{{font-family:'Plus Jakarta Sans',sans-serif!important;color:{NAVY};letter-spacing:-.01em}}
h3{{border-left:4px solid {BIRU};padding-left:.6rem;font-size:1.15rem!important}}
[data-testid="stHeader"]{{background:transparent}}
.block-container{{padding-top:2rem;max-width:1200px}}
[data-testid="stSidebar"]{{background:#FAF9F6;border-right:1px solid {BORDER};min-width:240px!important;max-width:240px!important}}
[data-testid="stSidebarNav"]{{display:none}}
[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"]{{border-radius:12px;padding:.5rem .8rem;color:{NAVY};font-family:'Plus Jakarta Sans',sans-serif}}
[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"]:hover{{background:#EEF3FA}}
[data-testid="stSidebar"] a[aria-current="page"]{{background:#DCE6F4!important;color:{BIRU}!important;font-weight:700}}
.ww-brand{{text-align:left;margin:.2rem 0 1.2rem}} .ww-brand b{{font-family:'Plus Jakarta Sans';font-size:1.5rem;display:block;line-height:1.1}}
.ww-brand span{{display:block;font-size:.8rem;letter-spacing:.12em;font-weight:600}} .ww-brand small{{color:{TEKS2};letter-spacing:.1em;font-size:.68rem}}
.ww-side-foot{{margin-top:2rem;padding-top:1rem;border-top:1px solid {BORDER};font-size:.8rem;color:{TEKS2}}}
.hero{{position:relative;padding:.2rem 0 1rem}} .hero h1{{font-size:2.8rem;line-height:1.05;font-weight:800;max-width:560px;margin:.2rem 0 .6rem;padding:0}}
.hero p{{max-width:560px;color:{NAVY};margin:0}} .ww-deco{{position:absolute;right:0;top:-1rem;pointer-events:none}}
.kicker{{color:{BIRU};font-size:.78rem;letter-spacing:.08em;font-weight:700}}
.kpi{{display:flex;gap:.9rem;align-items:center;background:#fff;border:1px solid {BORDER};border-radius:16px;padding:1rem;transition:box-shadow .2s;height:100%}}
.kpi:hover{{box-shadow:0 4px 14px rgba(32,43,70,.08)}}
.kpi-i{{width:48px;height:48px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:1.4rem;flex:none}}
.kpi-l{{font-weight:600;font-size:.9rem}} .kpi-v{{font-size:1.7rem;font-weight:700;line-height:1.2}} .kpi-s{{color:{TEKS2};font-size:.8rem}}
div[class*="st-key-card"]{{background:#fff;border:1px solid {BORDER};border-radius:16px;padding:.5rem .8rem;transition:box-shadow .2s}}
div[class*="st-key-card"]:hover{{box-shadow:0 4px 14px rgba(32,43,70,.06)}}
.pill{{display:inline-block;background:#EFEDE7;color:{TEKS2};border-radius:99px;padding:.1rem .6rem;font-size:.75rem}}
.banner{{border-radius:12px;padding:.7rem 1rem;margin:1rem 0;font-size:.9rem}}
.banner.info{{background:#E3ECF8}} .banner.info b{{color:{BIRU}}} .banner.warn{{background:#FBEBDD;border-left:4px solid {ORANYE}}}
.stDownloadButton button,.stButton button{{background:{BIRU};color:#fff;border:0;border-radius:10px}}
[data-testid="stDataFrame"]{{border:1px solid {BORDER};border-radius:12px;overflow:hidden}}
</style>"""

def num(x, d=2):
    if x is None or x != x:
        return TIDAK_ADA
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")

def juta_ton(x, d=2):
    return f"{num(x, d)} juta ton" if x == x and x is not None else TIDAK_ADA

def persen(x, d=1):
    return f"{num(x, d)}%" if x == x and x is not None else TIDAK_ADA

def _md(t):
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)

def sidebar():
    with st.sidebar:
        st.markdown(f'<div class="ww-brand">{LOGO}<b>WasteWise</b><span>INDONESIA</span><small>DATA STUDIO</small></div>',
                    unsafe_allow_html=True)
        for path, nama, ikon in NAV:
            st.page_link(path, label=nama, icon=ikon)
        st.markdown(f'<div class="ww-side-foot"><b>SIPSN KLHK</b><br>Sumber Data<br><br>v1.0.0</div>', unsafe_allow_html=True)

def setup(judul, ikon="♻️", kicker="WASTEWISE DATA STUDIO", deskripsi="", tab=None):
    st.set_page_config(page_title=f"{tab or judul} · WasteWise Indonesia", page_icon=ikon, layout="wide")
    st.markdown(CSS, unsafe_allow_html=True)
    sidebar()
    st.markdown(f'<div class="hero">{DEKOR}<div class="kicker">{kicker}</div><h1>{judul}</h1>'
                f'{f"<p>{deskripsi}</p>" if deskripsi else ""}</div>', unsafe_allow_html=True)

_n = [0]
def kartu():
    """Kartu putih berborder (dipakai sebagai chart/section container)."""
    _n[0] += 1
    return st.container(border=True, key=f"card_{_n[0]}")

def section(judul, n=None):
    pill = f' <span class="pill">{n}</span>' if n else ""
    st.markdown(f"### {judul}{pill}", unsafe_allow_html=True)

def kpi(label, nilai, satuan="", ikon="📊", warna="cobalt"):
    solid, pastel = AKSEN[warna]
    st.markdown(f'<div class="kpi"><div class="kpi-i" style="background:{pastel};color:{solid}">{ikon}</div>'
                f'<div><div class="kpi-l">{label}</div><div class="kpi-v">{nilai}</div><div class="kpi-s">{satuan}</div></div></div>',
                unsafe_allow_html=True)

_IKON = ["⚖️", "📍", "📅", "🗄️"]; _WARNA = ["cobalt", "apricot", "lavender", "teal"]
def kmetric(col, label, nilai, satuan=""):
    """Pengganti st.metric: kpi di dalam kolom."""

    with col:
        kpi(label, nilai, satuan, "📊", "cobalt")

def info(label, teks):
    st.markdown(f'<div class="banner info"><b>{label}</b> &nbsp;|&nbsp; {_md(teks)}</div>', unsafe_allow_html=True)

def peringatan(teks, **_):
    st.markdown(f'<div class="banner warn">{_md(teks)}</div>', unsafe_allow_html=True)

def cara_membaca(teks):
    info("Cara membaca dan keterbatasan", teks)

def footer():
    st.markdown(f'<div style="color:{TEKS2};font-size:.8rem;margin-top:1.5rem">Sumber: SIPSN KLHK (diakses {TANGGAL_AKSES}) · '
                f'Pengolahan: tim WasteWise · Data dibaca dari {sumber_data()}</div>', unsafe_allow_html=True)

def gaya(fig, tinggi=380):
    fig.update_layout(separators=",.", height=tinggi, template="plotly_white", colorway=PALET,
                      paper_bgcolor="#fff", plot_bgcolor="#fff", margin=dict(l=10, r=10, t=40, b=10),
                      font=dict(family="Inter, sans-serif", size=13, color=NAVY),
                      hoverlabel=dict(bgcolor=NAVY, font_color="#fff", font_family="Inter"),
                      legend=dict(orientation="h", y=-0.2))
    fig.update_xaxes(gridcolor="#EFEDE7", zeroline=False); fig.update_yaxes(gridcolor="#EFEDE7", zeroline=False)
    return fig

def pilih_tahun(df, kolom="tahun", key=None):
    th = sorted(df[kolom].dropna().unique())
    return st.selectbox("Tahun", th, index=len(th) - 1, key=key)
