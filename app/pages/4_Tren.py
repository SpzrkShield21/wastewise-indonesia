import plotly.graph_objects as go
import streamlit as st
from data_access import gold
from components import setup, cara_membaca, footer, gaya, num, BIRU, ORANYE

setup("Tren", "📈")
tr, se, ix, dw = (gold("agg_panel_tren"), gold("agg_panel_sensitivitas"),
                  gold("indeks_timbulan_panel"), gold("dim_waktu"))

def garis_dua_segmen(df, kolom, judul, satuan, ykolom_n="n_daerah"):
    fig = go.Figure()
    for (nama, warna) in [(c, w) for c, w in zip(sorted(df.rezim_definisi.unique()), [BIRU, ORANYE])]:
        s = df[df.rezim_definisi == nama].sort_values("tahun")
        for k, dash, lab in kolom:
            fig.add_scatter(x=s.tahun, y=s[k], mode="lines+markers", name=f"{lab} ({nama})",
                            line=dict(color=warna, dash=dash),
                            customdata=s[[ykolom_n]] if ykolom_n in s else None,
                            hovertemplate=f"{lab}<br>%{{x}}: %{{y:.1f}}{satuan}<br>n=%{{customdata[0]}} daerah<extra></extra>"
                            if ykolom_n in s else None)
    fig.add_vline(x=2022.5, line_dash="dash", line_color="grey",
                  annotation_text="2023: perubahan struktur data,<br>bukan perbandingan kinerja", annotation_position="top")
    fig.update_xaxes(dtick=1)
    fig.update_layout(title=judul)
    return fig

st.subheader("Persen terkelola pada daerah yang sama (panel tetap)")
fig = garis_dua_segmen(tr, [("kelola_berbobot_pct", "solid", "Rata-rata berbobot"),
                            ("kelola_median_pct", "dot", "Median")], "", "%")
fig.update_yaxes(title="% terkelola")
st.plotly_chart(gaya(fig, 440), use_container_width=True)
n = tr.groupby("rezim_definisi").n_daerah.first()
st.caption("Dua segmen sengaja tidak disambung: " + "; ".join(f"{k} memakai {num(v, 0)} daerah" for k, v in n.items())
           + ". Rata-rata berbobot dan median ditampilkan berdampingan.")

st.subheader("Cek ketahanan: panel tetap vs longgar")
p = st.radio("Panel", sorted(se.panel.unique()), horizontal=True)
s = se[se.panel == p]
fig = garis_dua_segmen(s, [("kelola_berbobot_pct", "solid", "Berbobot"), ("kelola_median_pct", "dot", "Median")], "", "%", "n_daerah")
st.plotly_chart(gaya(fig, 380), use_container_width=True)
st.caption(f"Panel {p}: n = {', '.join(num(x, 0) for x in s.sort_values('tahun').n_daerah)} daerah (urut tahun).")

st.subheader("Indeks timbulan pada panel tetap (tahun pertama = 100)")
i = ix.merge(dw, on="tahun")
fig = garis_dua_segmen(i, [("indeks_total", "solid", "Total"), ("indeks_median_daerah", "dot", "Median daerah")], "", "", "n_daerah")
st.plotly_chart(gaya(fig, 360), use_container_width=True)
st.caption("Setiap segmen dibaca sendiri. Tidak ada kesimpulan naik atau turun antara 2022 dan 2023.")

cara_membaca("Sejak 2023 definisi dan cakupan data berubah, jadi garis dipisah dua. Perubahan di antara dua "
             "segmen mencerminkan perubahan data, bukan perbaikan atau penurunan kinerja.")
footer()
