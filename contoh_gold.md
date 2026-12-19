# Contoh isi tabel gold

## agg_nasional_tahun (5 baris, 4 kolom)

tahun,n_daerah_melapor,timbulan_juta_ton,dalam_panel_tetap
2020,234,27.59,133
2021,232,28.59,133
2022,331,38.71,133


## agg_panel_sensitivitas (10 baris, 9 kolom)

panel,tahun,n_daerah,timbulan_juta_ton,kelola_berbobot_pct,kelola_median_pct,recycling_berbobot_pct,recycling_median_pct,rezim_definisi
tetap,2020,133,18.46,64.45,65.99,9.15,6.2,2020-2022
tetap,2021,133,18.05,67.93,71.6,12.53,9.99,2020-2022
tetap,2022,133,18.3,73.52,73.87,15.74,13.4,2020-2022


## agg_panel_tren (5 baris, 6 kolom)

tahun,rezim_definisi,n_daerah,timbulan_juta_ton,kelola_berbobot_pct,kelola_median_pct
2020,2020-2022,133,18.46,64.45,65.99
2021,2020-2022,133,18.05,67.93,71.6
2022,2020-2022,133,18.3,73.52,73.87


## agg_provinsi_tahun (186 baris, 16 kolom)

provinsi,tahun,n_melapor,timbulan_ton,kelola_berbobot_pct,kelola_median_pct,recycling_berbobot_pct,recycling_median_pct,kelola_median_ci_bawah,kelola_median_ci_atas,timbulan_juta_ton,rezim_definisi,lolos_ambang,label_data,peringkat_kelola_berbobot,peringkat_kelola_median
Aceh,2020,8,247624.5,70.59,67.35,5.83,1.61,36.13,71.78,0.25,2020-2022,True,peringkat_utama,4,7
Aceh,2021,6,196604.37,81.35,85.74,7.98,0.85,51.37,96.71,0.2,2020-2022,True,peringkat_utama,4,3
Aceh,2022,18,598630.37,55.51,47.91,5.09,1.1,36.28,66.97,0.6,2020-2022,True,peringkat_utama,21,18


## anomali_data (261 baris, 9 kolom)

tahun,provinsi,kabkota,id_kabkota,tabel,kolom,aturan,nilai,keterangan
2020,Aceh,Kab. Aceh Tengah,aceh__kabacehtengah,sumber,kawasan,sentinel_99999_99,99999.99,"nilai 99999,99 (penanda, bukan data) dikosongkan di clean"
2020,Bali,Kab. Tabanan,bali__kabtabanan,komposisi,jumlah 9 jenis,komposisi_jumlah_di_luar_rentang,125.0,"jumlah 9 jenis = 125,0; rentang sah 95-105"
2020,Jawa Timur,Kab. Gresik,jawatimur__kabgresik,rth,persen_luas_rth,persen_di_luar_0_100,283.9,"persen di luar 0-100; nilai asli dipertahankan, hanya diberi bendera"


## cakupan_data (190 baris, 11 kolom)

provinsi,tahun,n_wilayah_dim,n_capaian,n_komposisi_terisi,n_komposisi_valid,n_rth_valid,n_sumber_terisi,pct_capaian_dari_dim,pct_komposisi_valid_dari_dim,n_catatan_anomali
Aceh,2020,23,8,6,6,5,6,34.8,26.1,1
Aceh,2021,23,6,6,6,8,6,26.1,26.1,1
Aceh,2022,23,18,17,17,15,18,78.3,73.9,0


## cluster_evaluasi (4 baris, 13 kolom)

k,silhouette,inertia,calinski_harabasz,davies_bouldin,ukuran_min_pct,selisih_pusat_min_sd,ari_boot_median,ari_boot_p5,ari_seed_min,ari_kmeans_ward,terpilih,kategori_silhouette
3,0.197,1269.136,76.432,1.601,27.402,1.221,0.89,0.368,0.977,0.536,True,tidak ada struktur berarti (pengelompokan deskriptif)
4,0.186,1129.604,68.448,1.666,15.302,1.171,0.902,0.506,0.935,0.544,False,tidak ada struktur berarti (pengelompokan deskriptif)
5,0.19,1027.951,63.033,1.554,14.591,1.373,0.832,0.53,0.916,0.511,False,tidak ada struktur berarti (pengelompokan deskriptif)


## cluster_hasil (281 baris, 15 kolom)

id_kabkota,provinsi,kabkota,tahun,klaster,k_terpilih,status_stabilitas,kategori_silhouette,untuk_rekomendasi,keterangan,jarak_ke_pusat,silhouette_titik,pca_1,pca_2,nama_klaster
aceh__kabacehselatan,Aceh,Kab. Aceh Selatan,2024,1,3,stabil,tidak ada struktur berarti (pengelompokan deskriptif),False,pengelompokan deskriptif; tidak dipakai untuk rekomendasi,1.061,0.415,-2.179,-0.933,Timbulan lebih kecil; TPA open dumping; terkelola sangat rendah
aceh__kabacehtenggara,Aceh,Kab. Aceh Tenggara,2024,1,3,stabil,tidak ada struktur berarti (pengelompokan deskriptif),False,pengelompokan deskriptif; tidak dipakai untuk rekomendasi,1.075,0.226,-1.573,0.539,Timbulan lebih kecil; TPA open dumping; terkelola sangat rendah
aceh__kabacehtimur,Aceh,Kab. Aceh Timur,2024,1,3,stabil,tidak ada struktur berarti (pengelompokan deskriptif),False,pengelompokan deskriptif; tidak dipakai untuk rekomendasi,2.674,0.058,-0.342,-2.414,Timbulan lebih kecil; TPA open dumping; terkelola sangat rendah


## cluster_profil (3 baris, 29 kolom)

klaster,jml_timbulan_harian_median,persen_kelola_median,persen_recycling_rate_median,porsi_tpa_sanitary_median,Sisa Makanan_median,Kayu Ranting_median,Kertas/Karton_median,Plastik_median,Logam_median,Kain_median,Karet/Kulit_median,Kaca_median,Lainnya_median,jml_timbulan_harian_rata2,persen_kelola_rata2,persen_recycling_rate_rata2,porsi_tpa_sanitary_rata2,Sisa Makanan_rata2,Kayu Ranting_rata2,Kertas/Karton_rata2,Plastik_rata2,Logam_rata2,Kain_rata2,Karet/Kulit_rata2,Kaca_rata2,Lainnya_rata2,n_daerah,pct_daerah
1,110.434,3.555,1.795,0.0,31.075,13.4,10.0,18.635,3.5,3.0,2.2,2.0,6.55,171.421,8.385,5.141,0.123,33.853,15.575,10.523,19.211,4.236,3.248,3.087,3.056,8.51,106,37.7
2,182.68,67.475,16.81,1.0,44.12,10.96,10.38,17.01,2.22,2.0,1.47,1.65,5.5,306.126,67.334,19.065,0.947,42.522,12.587,11.333,17.691,3.292,2.563,1.78,2.363,7.329,98,34.9
3,364.548,13.07,8.21,0.0,44.52,5.64,12.48,20.0,1.0,1.17,0.85,1.0,5.21,473.143,14.396,10.031,0.147,43.623,9.906,12.837,22.529,1.883,1.727,0.942,1.361,6.947,77,27.4


## cluster_sensitivitas (5 baris, 5 kolom)

variasi,n_daerah,n_bersama_dgn_utama,silhouette,ari_vs_utama
RobustScaler,281.0,281.0,0.18,0.526
"nol_pengganti_0,1",281.0,281.0,0.231,0.631
"nol_pengganti_1,0",281.0,281.0,0.193,0.937


## dim_waktu (5 baris, 2 kolom)

tahun,rezim_definisi
2020,2020-2022
2021,2020-2022
2022,2020-2022


## dim_wilayah (475 baris, 4 kolom)

id_kabkota,provinsi,kabkota,id_district
aceh__kabacehbarat,Aceh,Kab. Aceh Barat,11.05
aceh__kabacehbaratdaya,Aceh,Kab. Aceh Barat Daya,11.12
aceh__kabacehbesar,Aceh,Kab. Aceh Besar,11.06


## fact_capaian (1545 baris, 19 kolom)

periode,jml_timbulan_harian,jml_timbulan_tahun,jml_pengurangan_tahun,persen_pengurangan,jml_penanganan_tahun,persen_penanganan,jml_kelola,persen_kelola,jml_daur_ulang,jml_bahan_baku,persen_recycling_rate,jml_sampah_tpa_sanitary_control,jml_sampah_tpa_open_dumping,id_kabkota,tahun,rezim_definisi,tpa_nol,persen_di_luar_rentang
2,57.5986,21023.4875,95.4548,0.454039,9274.6503,44.11566,9370.1051,44.569699,91.25,,0.434038,,,aceh__kabacehtimur,2020,2020-2022,False,False
2,101.5538,37067.1516,3648.5395,9.843053,22229.8136,59.971734,25878.3531,69.814787,1053.025,,2.840858,,,aceh__kabacehtengah,2020,2020-2022,False,False
2,43.5537,15897.095,443.475,2.789661,5299.7999,33.338166,5743.2749,36.127827,443.475,,2.789661,,,aceh__kabsimeulue,2020,2020-2022,False,False


## fact_komposisi (1190 baris, 15 kolom)

periode,Sisa Makanan,Kayu Ranting,Kertas/Karton,Plastik,Logam,Kain,Karet/Kulit,Kaca,Lainnya,id_kabkota,tahun,rezim_definisi,jumlah_baris,jumlah_valid
2,37.0,14.0,5.0,26.0,5.0,3.0,2.0,4.0,4.0,aceh__kabacehtimur,2020,2020-2022,100.0,True
2,22.0,18.0,7.0,26.0,3.0,11.0,5.0,5.0,3.0,aceh__kabacehtengah,2020,2020-2022,100.0,True
2,5.18,13.05,11.93,35.73,16.88,6.65,5.55,2.03,3.0,aceh__kabsimeulue,2020,2020-2022,100.0,True


## fact_rth (1223 baris, 9 kolom)

luas_wa_kab_kota,luas_wa_ibukota_kab,luas_rth,persen_luas_rth,id_kabkota,tahun,rezim_definisi,persen_di_luar_rentang,rth_valid
6041.0,77.6,0.0757,0.0,aceh__kabacehtimur,2020,2020-2022,False,True
3727.0,151.1,0.8222,0.02,aceh__kabacehjaya,2020,2020-2022,False,True
1.94,111.0,0.002,0.1,aceh__kabbenermeriah,2020,2020-2022,False,True


## indeks_timbulan_panel (5 baris, 3 kolom)

tahun,indeks_total,indeks_median_daerah
2020,100.0,100.0
2021,97.8,101.0
2022,99.1,101.8


## ketimpangan_tahun (15 baris, 11 kolom)

tahun,n_daerah,rata_rata,median,p10,p90,cv,p90_p10,p90_minus_p10,metrik,rezim_definisi
2020,234,323.061,159.52,47.366,813.617,1.253,17.177,766.251,jml_timbulan_harian,2020-2022
2021,232,337.64,184.759,56.016,796.182,1.175,14.214,740.166,jml_timbulan_harian,2020-2022
2022,331,320.407,165.916,49.761,786.459,1.233,15.805,736.698,jml_timbulan_harian,2020-2022


## panel_kabkota (1065 baris, 11 kolom)

id_kabkota,provinsi,kabkota,tahun,rezim_definisi,jml_timbulan_tahun,persen_kelola,persen_recycling_rate,n_tahun_ada,dalam_panel_tetap,dalam_panel_longgar
aceh__kabacehtimur,Aceh,Kab. Aceh Timur,2020,2020-2022,21023.4875,44.569699,0.434038,4,False,True
aceh__kabsimeulue,Aceh,Kab. Simeulue,2020,2020-2022,15897.095,36.127827,2.789661,4,False,True
aceh__kabacehjaya,Aceh,Kab. Aceh Jaya,2020,2020-2022,16876.505,68.401188,0.0,4,False,True


## profil_kabkota_terbaru (475 baris, 44 kolom)

id_kabkota,provinsi,kabkota,tahun_terbaru,rezim_definisi,jml_timbulan_harian,jml_timbulan_tahun,persen_kelola,persen_recycling_rate,tpa_nol,persen_di_luar_rentang,peringkat_persen_kelola,persentil_persen_kelola,peringkat_prov_persen_kelola,peringkat_persen_recycling_rate,persentil_persen_recycling_rate,n_nasional,n_provinsi,prov_n_melapor,prov_kelola_berbobot_pct,prov_kelola_median_pct,prov_label_data,tahun_komposisi_valid,komposisi_jumlah,Sisa Makanan,Kayu Ranting,Kertas/Karton,Plastik,Logam,Kain,Karet/Kulit,Kaca,Lainnya,jenis_dominan,jenis_dominan_pct,n_tahun_ada,dalam_panel_tetap,n_tahun_komposisi_valid,tahun_tidak_ada_di_data,tahun_klaster,klaster,nama_klaster,untuk_rekomendasi,status_rapor
aceh__kabacehbarat,Aceh,Kab. Aceh Barat,2024,2023-2024,102.554,37432.21,67.49,4.1,False,False,60,83.4,3,214,40.0,355,23,23,20.78,7.49,peringkat_utama,2024,100.0,57.0,3.3,6.0,24.0,4.0,3.0,1.0,1.2,0.5,Sisa Makanan,57.0,3,False,3,2020;2021,2024,2,TPA sanitary control; terkelola dan daur ulang lebih tinggi,False,lengkap
aceh__kabacehbaratdaya,Aceh,Kab. Aceh Barat Daya,2024,2023-2024,80.029,29210.585,7.49,7.49,False,False,224,37.2,12,182,49.0,355,23,23,20.78,7.49,peringkat_utama,2024,100.0,20.0,2.0,25.0,30.0,11.0,2.0,3.0,1.0,6.0,Plastik,30.0,3,False,3,2020;2021,2024,1,Timbulan lebih kecil; TPA open dumping; terkelola sangat rendah,False,lengkap
aceh__kabacehbesar,Aceh,Kab. Aceh Besar,2024,2023-2024,149.137,54434.932,1.85,1.85,False,False,266,25.4,17,243,31.8,355,23,23,20.78,7.49,peringkat_utama,2024,100.0,25.5,25.5,9.5,21.6,5.1,3.3,3.3,3.7,2.5,Sisa Makanan,25.5,2,False,2,2020;2021;2022,2024,1,Timbulan lebih kecil; TPA open dumping; terkelola sangat rendah,False,lengkap


## ranking_kabkota_tahun (1545 baris, 16 kolom)

id_kabkota,provinsi,kabkota,tahun,rezim_definisi,jml_timbulan_harian,persen_kelola,persen_recycling_rate,peringkat_persen_kelola,persentil_persen_kelola,peringkat_prov_persen_kelola,peringkat_persen_recycling_rate,persentil_persen_recycling_rate,peringkat_prov_persen_recycling_rate,n_nasional,n_provinsi
aceh__kabacehtimur,Aceh,Kab. Aceh Timur,2020,2020-2022,57.5986,44.569699,0.434038,132,44.0,6,170,27.8,5,234,8
aceh__kabacehtengah,Aceh,Kab. Aceh Tengah,2020,2020-2022,101.5538,69.814787,2.840858,83,65.0,3,131,44.4,3,234,8
aceh__kabsimeulue,Aceh,Kab. Simeulue,2020,2020-2022,43.5537,36.127827,2.789661,156,33.8,7,132,44.0,4,234,8


## skenario_potensi (870 baris, 10 kolom)

id_kabkota,provinsi,kabkota,tahun,timbulan_ton,sisa_makanan_pct,sisa_makanan_ton,porsi_kompos_pct,potensi_ton,asumsi
aceh__kabacehselatan,Aceh,Kab. Aceh Selatan,2024,34963.35,30.08,10516.976,10,1051.698,porsi dikompos 10% (asumsi)
aceh__kabacehselatan,Aceh,Kab. Aceh Selatan,2024,34963.35,30.08,10516.976,30,3155.093,porsi dikompos 30% (asumsi)
aceh__kabacehselatan,Aceh,Kab. Aceh Selatan,2024,34963.35,30.08,10516.976,50,5258.488,porsi dikompos 50% (asumsi)


## skenario_provinsi (102 baris, 7 kolom)

provinsi,porsi_kompos_pct,n_daerah,timbulan_tercakup_ton,sisa_makanan_ton,potensi_ton,potensi_pct_timbulan_tercakup
Aceh,10,22,886561.794,268800.332,26880.033,3.032
Aceh,30,22,886561.794,268800.332,80640.1,9.096
Aceh,50,22,886561.794,268800.332,134400.166,15.16


## skenario_ringkasan (3 baris, 9 kolom)

porsi_kompos_pct,n_daerah,timbulan_tercakup_ton,sisa_makanan_ton,potensi_ton,potensi_pct_timbulan_tercakup,n_daerah_capaian_2024,pct_daerah_tercakup,catatan
10,290,31123139.56,13270372.331,1327037.233,4.264,355,81.69,"perkiraan pada asumsi tertentu, bukan target dan bukan ramalan"
30,290,31123139.56,13270372.331,3981111.699,12.791,355,81.69,"perkiraan pada asumsi tertentu, bukan target dan bukan ramalan"
50,290,31123139.56,13270372.331,6635186.166,21.319,355,81.69,"perkiraan pada asumsi tertentu, bukan target dan bukan ramalan"


## status_data_wilayah (2375 baris, 12 kolom)

id_kabkota,tahun,capaian_ada,komposisi_ada_baris,komposisi_terisi,komposisi_valid,rth_ada,rth_valid,sumber_terisi,dalam_panel_tetap,status_lapor,status_komposisi
aceh__kabacehbarat,2020,False,False,False,False,False,False,False,False,tidak_ada_di_data,tidak_ada_baris
aceh__kabacehbarat,2021,False,False,False,False,True,True,False,False,tidak_ada_di_data,tidak_ada_baris
aceh__kabacehbarat,2022,True,True,True,True,True,True,True,False,ada_di_data,valid

