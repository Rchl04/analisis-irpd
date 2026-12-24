<div align="center">

# Dashboard Analisis Penjualan & Prioritas Stok Apotek

**Analisis data transaksi apotek ritel (2023–2025) dengan metode Pareto ABC & deteksi risiko *stockout*.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

<br>

[![Live Demo](https://img.shields.io/badge/Buka_Live_Dashboard-10b981?style=for-the-badge)](https://pharmacy-stock-rchl.streamlit.app/)

</div>

---

## Ringkasan
Dashboard interaktif untuk mengevaluasi performa penjualan (**Rp 12,60 M** dari **2.971 jenis produk**), mengelompokkan produk prioritas (**Kelas A, B, C**), dan memantau frekuensi kekosongan stok (*stockout*) pada data apotek ritel periode 2023–2025.

## Temuan Utama
* **Pareto ABC:** Hanya **697 produk Kelas A (23,5%)** yang menyumbang **80% total omzet**, sementara **52,1% produk (Kelas C)** hanya berkontribusi **5% omzet**.
* **Risiko Stok Kosong:** Sebanyak **~99% produk Kelas A** tercatat pernah kosong dengan total **16.232 kejadian *stockout***, sehingga butuh *safety stock* dan *reorder point* yang lebih ketat.
* **Kualitas Master Data:** Kategori *Belum Terkategori* masih menyumbang sekitar **Rp 2,82 M** dan perlu dirapikan untuk akurasi pelaporan.

## Sumber Data
Dataset transaksi apotek ritel (IRPD 2023–2025) diambil dari [Nama Dataset / Sumber Asli](https://link-dataset-kamu-di-sini).
