"""Komponen bersama: format angka Indonesia, kotak cara membaca, footer, gaya grafik."""
import streamlit as st
from data_access import sumber_data

TIDAK_ADA = "tidak ada di data SIPSN"
TANGGAL_AKSES = "[isi tanggal akses]"   # TODO: isi sesuai docs/sumber_data.md
BIRU, ORANYE, ABU = "#4A6FB5", "#F0A67C", "#B8C2D6"
SKALA = [[0, "#E3EAF7"], [1, "#2F4E9A"]]
JENIS = ["Sisa Makanan", "Kayu Ranting", "Kertas/Karton", "Plastik", "Logam",
         "Kain", "Karet/Kulit", "Kaca", "Lainnya"]

def num(x, d=2):
    """1330000.5 -> '1.330.000,50' ; kosong -> 'tidak ada di data SIPSN'."""
    if x is None or x != x:
        return TIDAK_ADA
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")

def juta_ton(x, d=2):
    return f"{num(x, d)} juta ton" if x == x and x is not None else TIDAK_ADA

def persen(x, d=1):
    return f"{num(x, d)}%" if x == x and x is not None else TIDAK_ADA

def setup(judul, ikon="♻️"):
    st.set_page_config(page_title=f"{judul} · WasteWise Indonesia", page_icon=ikon, layout="wide")
    st.markdown("""<style>
    .block-container{padding-top:2rem}
    [data-testid="stMetricValue"]{font-weight:700;color:#14214A}
    .kicker{color:#4A6FB5;font-size:.8rem;letter-spacing:.08em;font-weight:600}
    </style>""", unsafe_allow_html=True)
    st.markdown(f'<div class="kicker">WASTEWISE INDONESIA</div>', unsafe_allow_html=True)
    st.title(judul)

def cara_membaca(teks):
    st.info(f"**Cara membaca dan keterbatasan.** {teks}", icon="ℹ️")

def footer():
    st.divider()
    st.caption(f"Sumber: SIPSN KLHK (diakses {TANGGAL_AKSES}) · Pengolahan: tim WasteWise · "
               f"Data dibaca dari {sumber_data()}")

def gaya(fig, tinggi=380):
    fig.update_layout(separators=",.", height=tinggi, template="plotly_white",
                      margin=dict(l=10, r=10, t=40, b=10), font=dict(size=13),
                      legend=dict(orientation="h", y=-0.2))
    return fig

def pilih_tahun(df, kolom="tahun", key=None):
    th = sorted(df[kolom].dropna().unique())
    return st.selectbox("Tahun", th, index=len(th) - 1, key=key)
