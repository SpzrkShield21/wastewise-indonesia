import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from data_access import gold
from components import kmetric, peringatan, setup, cara_membaca, footer, gaya, num, persen, TIDAK_ADA, JENIS, BIRU, ORANYE

setup("Rapor Kota Saya", "📍")
pf, st_w = gold("profil_kabkota_terbaru"), gold("status_data_wilayah")

c = st.columns(2)
prov = c[0].selectbox("Provinsi", sorted(pf.provinsi.dropna().unique()))
sub = pf[pf.provinsi == prov].sort_values("kabkota")
kab = c[1].selectbox("Kabupaten/Kota", sub.kabkota)
r = sub[sub.kabkota == kab].iloc[0]

st.subheader(kab)
tt = r.tahun_terbaru
st.write(f"**Data terakhir: tahun {int(tt)}**" if pd.notna(tt) else f"**Data capaian: {TIDAK_ADA}**")
st.caption(f"Status rapor: {str(r.status_rapor).replace('_', ' ')}")
if pd.notna(r.tahun_tidak_ada_di_data) and str(r.tahun_tidak_ada_di_data):
    st.caption(f"Tahun yang {TIDAK_ADA}: {str(r.tahun_tidak_ada_di_data).replace(';', ', ')}")

k = st.columns(4)
kmetric(k[0], "Timbulan harian", f"{num(r.jml_timbulan_harian, 1)} ton" if pd.notna(r.jml_timbulan_harian) else TIDAK_ADA)
kmetric(k[1], "Terkelola", persen(r.persen_kelola))
kmetric(k[2], "Daur ulang", persen(r.persen_recycling_rate))
kmetric(k[3], "Peringkat di provinsi",
            f"{num(r.peringkat_prov_persen_kelola, 0)} dari {num(r.n_provinsi, 0)}"
            if pd.notna(r.peringkat_prov_persen_kelola) else TIDAK_ADA)
if pd.notna(r.persen_kelola) and r.persen_kelola == 0:
    peringatan("Persen terkelola 0 belum tentu nol nyata.")
if pd.notna(r.peringkat_persen_kelola):
    st.caption(f"Peringkat nasional {num(r.peringkat_persen_kelola, 0)} dari {num(r.n_nasional, 0)} daerah "
               f"(tahun {int(tt)}). Rata-rata berbobot provinsi: {persen(r.prov_kelola_berbobot_pct)} "
               f"(n={num(r.prov_n_melapor, 0)} daerah melapor).")

st.subheader("Komposisi sampah")
if pd.notna(r.komposisi_jumlah):
    v = [r[j] for j in JENIS]
    fig = go.Figure(go.Bar(x=v, y=JENIS, orientation="h", marker_color=[ORANYE if j == r.jenis_dominan else BIRU for j in JENIS],
                           text=[f"{num(x, 1)}%" for x in v], textposition="outside"))
    fig.update_yaxes(autorange="reversed"); fig.update_xaxes(title="% dari timbulan")
    st.plotly_chart(gaya(fig, 360), use_container_width=True)
    st.caption(f"Data komposisi tahun {int(r.tahun_komposisi_valid)}. Jenis dominan: {r.jenis_dominan} ({persen(r.jenis_dominan_pct)}).")
else:
    st.write("Komposisi tidak tersedia (" + TIDAK_ADA + ").")

st.subheader("Ketersediaan data per tahun")
s = st_w[st_w.id_kabkota == r.id_kabkota].sort_values("tahun")
s = s.assign(Capaian=s.status_lapor.str.replace("_", " ").replace({"tidak ada di data": TIDAK_ADA}),
             Komposisi=s.status_komposisi.str.replace("_", " "))
st.dataframe(s[["tahun", "Capaian", "Komposisi"]].rename(columns={"tahun": "Tahun"}), hide_index=True, use_container_width=True)
st.caption("Dari 25 file SIPSN tidak bisa dibedakan 'belum melapor' dari 'tidak dipublikasikan'.")

st.subheader("Pengelompokan dan saran umum")
if pd.notna(r.nama_klaster):
    st.write(f"Kelompok (pengelompokan deskriptif): **{r.nama_klaster}**")
else:
    st.write("Daerah ini **belum dikelompokkan**.")
if pd.notna(r.jenis_dominan):
    st.write(f"Karena jenis sampah terbanyak adalah **{str(r.jenis_dominan).lower()}**, daerah dengan komposisi serupa "
             "biasanya mulai dari pemilahan jenis tersebut di sumbernya. Ini saran umum, bukan hasil yang dijamin.")
st.caption("Saran tidak berasal dari kelompok daerah, dan tidak mengklaim hasil.")

cara_membaca("Rapor memakai data terakhir yang tersedia untuk tiap daerah, jadi tahunnya bisa berbeda antar daerah. "
             "Data kosong berarti tidak ada di data SIPSN, bukan nol.")
footer()
