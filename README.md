<div align="center">

# Dashboard Analisis Penjualan & Prioritas Stok Apotek

**Analisis data transaksi apotek ritel (2023–2025) dengan metode Pareto ABC & deteksi risiko *stockout*.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Google Colab](https://img.shields.io/badge/Google_Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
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
* **Pareto ABC:** Sebanyak **23,5% jenis produk (Kelas A)** menghasilkan **80% total penjualan**, sementara **52,1% jenis produk (Kelas C)** hanya berkontribusi **5%**.
* **Risiko Stok Kosong:** Sekitar **99% produk Kelas A** tercatat pernah kehabisan stok (**16.232 kejadian**), sehingga ketersediaan produk prioritas perlu dijaga lebih ketat.
* **Kategori Data:** Sekitar **Rp 2,82 M** penjualan masih belum memiliki kategori dan perlu dirapikan agar pelaporan lebih akurat.

## Sumber Data
Dataset transaksi apotek ritel (IRPD 2023–2025) dari [Mendeley Data](https://data.mendeley.com/datasets/w6zjtdjk9m/3).
