import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from data_access import gold
from components import (setup, cara_membaca, footer, gaya, num, TIDAK_ADA,
                        BIRU, ORANYE, SKALA)

setup("Memahami kondisi sampah Indonesia", "♻️")
st.write("Jelajahi data pengelolaan sampah kabupaten/kota berdasarkan data SIPSN KLHK 2020–2024.")

nas = gold("agg_nasional_tahun").sort_values("tahun")
cak = gold("cakupan_data")
terbaru = int(nas["tahun"].max())
tahun = st.selectbox("Tahun", sorted(nas["tahun"], reverse=True), index=0)
r = nas[nas["tahun"] == tahun].iloc[0]

k = st.columns(4)
with k[0]:
    with st.container(border=True):
        st.metric("Timbulan sampah", f"{num(r.timbulan_juta_ton)} juta ton")
        st.caption(f"dari {num(r.n_daerah_melapor, 0)} daerah yang ada di data")
with k[1]:
    with st.container(border=True):
        st.metric("Daerah melapor", num(r.n_daerah_melapor, 0)); st.caption("kabupaten/kota")
with k[2]:
    with st.container(border=True):
        st.metric("Tahun data terbaru", terbaru); st.caption("data SIPSN yang tersedia")
with k[3]:
    with st.container(border=True):
        st.metric("Panel tetap", num(r.dalam_panel_tetap, 0)); st.caption("daerah konsisten")

c1, c2 = st.columns(2)
with c1:
    st.subheader("Timbulan sampah nasional")
    d = nas.assign(th=nas.tahun.astype(str))
    fig = go.Figure(go.Bar(
        x=d.th, y=d.timbulan_juta_ton,
        marker_color=[ORANYE if t == tahun else BIRU for t in d.tahun],
        text=[f"{num(v)}<br>n={num(n, 0)}" for v, n in zip(d.timbulan_juta_ton, d.n_daerah_melapor)],
        textposition="outside"))
    if "2023" in d.th.tolist():
        i = d.th.tolist().index("2023")
        fig.add_vline(x=i - 0.5, line_dash="dash", line_color="grey",
                      annotation_text="perubahan struktur data", annotation_position="top")
    fig.update_yaxes(title="juta ton", rangemode="tozero")
    st.plotly_chart(gaya(fig), use_container_width=True)
    st.caption("n = jumlah daerah yang ada di data tiap tahun. Total antartahun tidak dibandingkan "
               "langsung karena cakupan berubah.")
with c2:
    st.subheader("Cakupan pelaporan provinsi")
    pv = cak.pivot_table(index="provinsi", columns="tahun", values="pct_capaian_dari_dim", aggfunc="first")
    pv = pv.reindex(columns=sorted(cak.tahun.unique()))
    fig = px.imshow(pv, aspect="auto", color_continuous_scale=SKALA, zmin=0, zmax=100,
                    labels=dict(color="% daerah ada di data"))
    fig.update_traces(hovertemplate="%{y}, %{x}: %{z:.1f}% daerah ada di data<extra></extra>")
    fig.update_xaxes(type="category", side="top")
    st.plotly_chart(gaya(fig, 620), use_container_width=True)
    st.caption(f"Warna = persen daerah di provinsi yang ada di data SIPSN. Sel kosong = {TIDAK_ADA}, bukan nol.")

st.subheader("Jelajahi data lebih lanjut")
hal = [("pages/1_Peringkat.py", "Peringkat", "Bagaimana daerah dibandingkan?", "🏆"),
       ("pages/2_Rapor_Kota_Saya.py", "Rapor Kota Saya", "Bagaimana kondisi kotaku?", "📍"),
       ("pages/3_Kualitas_Data.py", "Kualitas Data", "Seberapa lengkap datanya?", "🛡️"),
       ("pages/4_Tren.py", "Tren", "Bagaimana perkembangan data?", "📈"),
       ("pages/5_Tipologi.py", "Tipologi", "Daerah mana yang serupa?", "🧩"),
       ("pages/6_Skenario.py", "Skenario", "Bagaimana potensi pengomposan?", "🎚️")]
cols = st.columns(3)
for i, (p, nama, tanya, ik) in enumerate(hal):
    with cols[i % 3]:
        with st.container(border=True):
            st.page_link(p, label=f"**{nama}**", icon=ik)
            st.caption(tanya)

cara_membaca("Cakupan pelaporan berbeda antar tahun dan antar daerah, dan sejak 2023 struktur data berubah. "
             "Karena itu angka nasional tiap tahun tidak untuk dibandingkan langsung; lihat halaman Tren untuk "
             "perbandingan yang adil. Tanpa data berarti tidak ada di data SIPSN, bukan nol.")
footer()
