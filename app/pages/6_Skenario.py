import plotly.graph_objects as go
import streamlit as st
from data_access import gold
from components import setup, cara_membaca, footer, gaya, num, BIRU

setup("Skenario pengomposan sisa makanan", "🎚️")
rg, pv, pt = gold("skenario_ringkasan"), gold("skenario_provinsi"), gold("skenario_potensi")

st.warning("**Perkiraan pada asumsi tertentu, bukan target dan bukan ramalan.**")
porsi = st.radio("Porsi sisa makanan yang dikompos", sorted(rg.porsi_kompos_pct.unique()),
                 format_func=lambda x: f"{int(x)}%", horizontal=True)
r = rg[rg.porsi_kompos_pct == porsi].iloc[0]

k = st.columns(3)
k[0].metric("Potensi dikompos", f"{num(r.potensi_ton / 1e6)} juta ton")
k[1].metric("Setara dengan", f"{num(r.potensi_pct_timbulan_tercakup, 1)}% timbulan")
k[2].metric("Daerah tercakup", f"{num(r.n_daerah, 0)} dari {num(r.n_daerah_capaian_2024, 0)}")
st.caption(f"Hanya {num(r.n_daerah, 0)} dari {num(r.n_daerah_capaian_2024, 0)} daerah yang punya data timbulan "
           "dan komposisi (tahun 2024). Angka ini tidak dijumlahkan dengan pengurangan yang sudah ada.")

st.subheader("Per provinsi")
d = pv[pv.porsi_kompos_pct == porsi].sort_values("potensi_ton")
fig = go.Figure(go.Bar(y=d.provinsi, x=d.potensi_ton / 1e3, orientation="h", marker_color=BIRU,
                       customdata=d[["n_daerah"]], hovertemplate="%{y}: %{x:,.1f} ribu ton<br>n=%{customdata[0]} daerah<extra></extra>"))
fig.update_xaxes(title="ribu ton per tahun")
st.plotly_chart(gaya(fig, max(420, 24 * len(d))), use_container_width=True)
st.caption(f"{len(d)} provinsi; n daerah tercakup tampil saat diarahkan kursor.")

st.subheader("Per kabupaten/kota")
p = st.selectbox("Provinsi", sorted(pt.provinsi.unique()))
x = pt[(pt.provinsi == p) & (pt.porsi_kompos_pct == porsi)].sort_values("potensi_ton", ascending=False)
st.dataframe(x[["kabkota", "tahun", "timbulan_ton", "sisa_makanan_pct", "sisa_makanan_ton", "potensi_ton", "asumsi"]],
             hide_index=True, use_container_width=True)
st.caption(f"{len(x)} daerah di {p} yang tercakup.")

cara_membaca(f"Skenario menghitung berapa ton sisa makanan yang bisa menjadi kompos jika {int(porsi)}% dari sisa "
             "makanan dikompos. Ini asumsi hitungan sederhana: tanpa biaya, fasilitas, dan kemauan warga.")
footer()
