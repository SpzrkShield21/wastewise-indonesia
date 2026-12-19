import plotly.express as px
import streamlit as st
from data_access import gold
from components import peringatan, PALET, setup, cara_membaca, footer, gaya, num

setup("Tipologi", "🧩")
ch, cp, ce, dw = gold("cluster_hasil"), gold("cluster_profil"), gold("cluster_evaluasi"), gold("dim_wilayah")

n_k, n_all = ch.id_kabkota.nunique(), dw.id_kabkota.nunique()
peringatan(f"**Pengelompokan deskriptif.** Dikelompokkan: {num(n_k, 0)} daerah. "
           f"Belum dikelompokkan: {num(n_all - n_k, 0)} dari {num(n_all, 0)} daerah (datanya belum cukup).")

nama = ch.drop_duplicates("klaster").set_index("klaster").nama_klaster
st.subheader("Peta kelompok daerah")
d = ch.assign(Kelompok=ch.nama_klaster)
fig = px.scatter(d, x="pca_1", y="pca_2", color="Kelompok", color_discrete_sequence=PALET, hover_name="kabkota",
                 hover_data={"provinsi": True, "pca_1": False, "pca_2": False, "Kelompok": False})
fig.update_xaxes(title="Komponen utama 1"); fig.update_yaxes(title="Komponen utama 2")
st.plotly_chart(gaya(fig, 480), use_container_width=True)
st.caption(f"n = {num(n_k, 0)} daerah. Jarak dua titik menunjukkan kemiripan; kelompok saling tumpang tindih.")

st.subheader("Ciri tiap kelompok (nilai tengah)")
p = cp.assign(Kelompok=cp.klaster.map(nama))
st.dataframe(p[["klaster", "Kelompok", "n_daerah", "pct_daerah", "jml_timbulan_harian_median",
                "persen_kelola_median", "persen_recycling_rate_median"]].rename(columns={
    "klaster": "No.", "n_daerah": "Jumlah daerah", "pct_daerah": "% daerah",
    "jml_timbulan_harian_median": "Timbulan harian (ton)", "persen_kelola_median": "% terkelola",
    "persen_recycling_rate_median": "% daur ulang"}),
    hide_index=True, use_container_width=True)

st.subheader("Seberapa kuat pengelompokannya?")
t = ce[ce.terpilih].iloc[0]
st.write(f"Jumlah kelompok terpilih: **{int(t.k)}**. Nilai silhouette {num(t.silhouette, 3)}: *{t.kategori_silhouette}*.")
st.caption("Artinya kelompok ini ringkasan deskriptif, bukan golongan yang tegas, dan tidak dipakai untuk rekomendasi.")
with st.expander("Perbandingan jumlah kelompok"):
    st.dataframe(ce[["k", "silhouette", "ukuran_min_pct", "ari_boot_median", "terpilih"]], hide_index=True)

cara_membaca("Kelompok hanya merangkum daerah yang mirip dalam data. Tidak ada saran tindakan yang diturunkan dari "
             "kelompok ini, dan hasilnya tidak untuk menilai baik-buruknya suatu daerah.")
footer()
