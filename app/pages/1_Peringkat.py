import numpy as np
import plotly.graph_objects as go
import streamlit as st
from data_access import gold
from components import setup, cara_membaca, footer, gaya, num, pilih_tahun, BIRU, ABU

setup("Peringkat", "🏆")
ap, rk, kt = gold("agg_provinsi_tahun"), gold("ranking_kabkota_tahun"), gold("ketimpangan_tahun")

c = st.columns(2)
with c[0]:
    tahun = pilih_tahun(ap)
with c[1]:
    mode = st.radio("Ukuran", ["Rata-rata berbobot", "Median daerah"], horizontal=True)
col, pk = (("kelola_berbobot_pct", "peringkat_kelola_berbobot") if mode.startswith("Rata")
           else ("kelola_median_pct", "peringkat_kelola_median"))

st.subheader(f"Persen sampah terkelola per provinsi, {tahun}")
d = ap[ap.tahun == tahun].copy()
d["nama"] = np.where(d.lolos_ambang, d.provinsi, d.provinsi + " (data terbatas)")
d = d.sort_values(col, ascending=True)
fig = go.Figure(go.Bar(
    y=d.nama, x=d[col], orientation="h",
    marker_color=[BIRU if o else ABU for o in d.lolos_ambang],
    text=[f"{num(v, 1)}% · n={num(n, 0)}" for v, n in zip(d[col], d.n_melapor)],
    textposition="outside"))
fig.update_xaxes(title="% terkelola", range=[0, 115])
st.plotly_chart(gaya(fig, max(420, 24 * len(d))), use_container_width=True)
st.caption(f"{len(d)} provinsi, n = jumlah daerah melapor di tiap provinsi. Abu-abu = data terbatas "
           "(jumlah daerah melapor terlalu sedikit untuk peringkat yang kokoh).")

t = d.sort_values(pk)[[pk, "provinsi", "n_melapor", col, "kelola_median_ci_bawah", "kelola_median_ci_atas", "lolos_ambang"]]
t = t.rename(columns={pk: "Peringkat", "provinsi": "Provinsi", "n_melapor": "Daerah melapor", col: "% terkelola",
                      "kelola_median_ci_bawah": "Median batas bawah", "kelola_median_ci_atas": "Median batas atas"})
t["Catatan"] = np.where(t.lolos_ambang, "", "data terbatas")
st.dataframe(t.drop(columns="lolos_ambang"), hide_index=True, use_container_width=True)
st.caption("Persen terkelola 0 belum tentu nol nyata (angka 0 muncul sejak 2023). Peringkat dihitung per tahun; "
           "peringkat tidak dibandingkan antara 2022 dan 2023.")

st.subheader(f"Peringkat kabupaten/kota, {tahun}")
r = rk[rk.tahun == tahun]
prov = st.selectbox("Provinsi", ["Semua"] + sorted(r.provinsi.unique()))
if prov != "Semua":
    r = r[r.provinsi == prov]
r = r.sort_values("peringkat_persen_kelola")
st.dataframe(r[["kabkota", "provinsi", "persen_kelola", "peringkat_persen_kelola", "n_nasional",
                "peringkat_prov_persen_kelola", "n_provinsi"]].rename(columns={
    "kabkota": "Kab./Kota", "provinsi": "Provinsi", "persen_kelola": "% terkelola",
    "peringkat_persen_kelola": "Peringkat nasional", "n_nasional": "dari (nasional)",
    "peringkat_prov_persen_kelola": "Peringkat provinsi", "n_provinsi": "dari (provinsi)"}),
    hide_index=True, use_container_width=True)
st.caption(f"{len(r)} daerah ditampilkan.")

st.subheader("Kesenjangan antardaerah")
k = kt[kt.tahun == tahun][["metrik", "n_daerah", "median", "p10", "p90", "p90_minus_p10", "cv"]]
st.dataframe(k, hide_index=True, use_container_width=True)
st.caption("p10 dan p90 = daerah di urutan 10% terbawah dan 10% teratas. Semakin lebar selisihnya, semakin timpang.")

cara_membaca("Peringkat hanya membandingkan daerah dalam tahun yang sama. Provinsi dengan sedikit daerah melapor "
             "ditandai 'data terbatas' dan sebaiknya tidak dibaca sebagai penilaian kinerja.")
footer()
