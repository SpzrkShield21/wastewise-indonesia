import plotly.express as px
import streamlit as st
from data_access import gold
from components import setup, cara_membaca, footer, gaya, SKALA

setup("Kualitas Data", "🛡️")
cak, an = gold("cakupan_data"), gold("anomali_data")

st.subheader("Kelengkapan data per provinsi")
tahun = st.selectbox("Tahun", sorted(cak.tahun.unique()), index=len(cak.tahun.unique()) - 1)
d = cak[cak.tahun == tahun].sort_values("pct_capaian_dari_dim")
fig = px.bar(d, y="provinsi", x=["pct_capaian_dari_dim", "pct_komposisi_valid_dari_dim"], barmode="group",
             orientation="h", labels={"value": "% dari daerah di provinsi", "variable": ""})
fig.for_each_trace(lambda t: t.update(name={"pct_capaian_dari_dim": "Capaian ada", "pct_komposisi_valid_dari_dim": "Komposisi valid"}[t.name]))
st.plotly_chart(gaya(fig, max(420, 30 * len(d))), use_container_width=True)
st.caption(f"{len(d)} provinsi. n daerah tiap provinsi ada di tabel di bawah.")
st.dataframe(d[["provinsi", "n_wilayah_dim", "n_capaian", "n_komposisi_valid", "n_rth_valid", "n_catatan_anomali"]].rename(columns={
    "provinsi": "Provinsi", "n_wilayah_dim": "Jumlah daerah", "n_capaian": "Capaian ada",
    "n_komposisi_valid": "Komposisi valid", "n_rth_valid": "RTH valid", "n_catatan_anomali": "Perlu dilihat"}),
    hide_index=True, use_container_width=True)

st.subheader("Data yang perlu dilihat")
a = an[an.tahun == tahun] if st.checkbox("Hanya tahun terpilih", True) else an
agg = a.groupby("aturan").size().reset_index(name="jumlah").sort_values("jumlah")
st.plotly_chart(gaya(px.bar(agg, y="aturan", x="jumlah", orientation="h"), 300), use_container_width=True)
st.caption(f"{len(a)} catatan. Ini penanda 'perlu dilihat', bukan berarti data salah.")
st.dataframe(a[["tahun", "provinsi", "kabkota", "tabel", "kolom", "aturan", "nilai", "keterangan"]],
             hide_index=True, use_container_width=True)

st.subheader("Unduh data")
c = st.columns(4)
for col, nama in zip(c, ["fact_capaian", "fact_komposisi", "fact_rth", "anomali_data"]):
    col.download_button(f"{nama}.csv", gold(nama).to_csv(index=False).encode("utf-8"), f"{nama}.csv", "text/csv")

cara_membaca("Halaman ini menunjukkan seberapa lengkap data tiap provinsi. Cakupan rendah berarti datanya tidak "
             "ada atau tidak dipublikasikan di SIPSN, bukan berarti daerahnya tidak mengelola sampah.")
footer()
