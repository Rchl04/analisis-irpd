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
Dashboard interaktif untuk mengevaluasi performa penjualan, mengelompokkan produk prioritas (**Kelas A, B, C**), dan memantau frekuensi kekosongan stok (*stockout*) pada data apotek ritel periode 2023–2025.

## Temuan Utama
* **23,5% jenis produk (Kelas A)** menyumbang **80% total omzet**.
* **~99% produk Kelas A** tercatat pernah mengalami stok kosong, sehingga butuh *safety stock* yang lebih ketat.

## Cara Menjalankan di Lokal
```bash
pip install -r requirements.txt
streamlit run app.py
