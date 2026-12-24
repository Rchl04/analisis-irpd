import streamlit as st
import pandas as pd
import plotly.express as px

# --- KONFIGURASI HALAMAN ---
st.set_page_config(
    page_title="Dashboard Analisis Apotek & Prioritas Stok",
    page_icon="💊",
    layout="wide"
)

# --- LOAD DATA ---
@st.cache_data
def load_data():
    monthly_rev = pd.read_csv("monthly_rev.csv")
    cat_rev = pd.read_csv("cat_rev.csv")
    hourly_tx = pd.read_csv("hourly_tx.csv")
    abc = pd.read_csv("abc_analysis.csv")
    stock_tx = pd.read_csv("stock_tx.csv")
    stockout = pd.read_csv("stockout_kelas_a.csv")
    return monthly_rev, cat_rev, hourly_tx, abc, stock_tx, stockout

monthly_rev, cat_rev, hourly_tx, abc, stock_tx, stockout = load_data()

# Pastikan format angka rapi
total_revenue_m = monthly_rev["TotalPrice"].sum() / 1e9
total_produk = len(abc)
kelas_a = abc[abc["ABC_Class"].str.contains("Kelas A")]
total_stockout = stockout["Frekuensi_Kosong"].sum()
produk_a_kosong = len(stockout)

# --- HEADER ---
st.title("💊 Dashboard Analisis Penjualan & Prioritas Stok Apotek (2023–2025)")
st.markdown(
    "Studi kasus berbasis data transaksi apotek ritel (IRPD) dengan fokus pada **optimasi stok produk prioritas (ABC / Pareto 80/20)** "
    "dan **deteksi risiko kekosongan barang (*stockout*)**."
)

# --- KPI CARDS ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"Rp {total_revenue_m:,.2f} M")
col2.metric("Total Produk (SKU)", f"{total_produk:,} Obat")
col3.metric("Produk Kelas A (80% Omzet)", f"{len(kelas_a):,} Obat ({len(kelas_a)/total_produk*100:.1f}%)")
col4.metric("Kejadian Stok Kosong (Kelas A)", f"{total_stockout:,}x", delta=f"{produk_a_kosong} dari {len(kelas_a)} obat", delta_color="inverse")

st.divider()

# --- TABS NAVIGASI ---
tab1, tab2, tab3 = st.tabs([
    "📈 Ringkasan Bisnis",
    "🏆 Analisis ABC (Pareto 80/20)",
    "🚨 Risiko Stok Kosong"
])

# ==================== TAB 1: RINGKASAN BISNIS ====================
with tab1:
    st.subheader("Tren Penjualan Bulanan (2023–2025)")
    monthly_rev["Revenue_Jt"] = monthly_rev["TotalPrice"] / 1e6
    fig_trend = px.line(
        monthly_rev,
        x="YearMonth",
        y="Revenue_Jt",
        markers=True,
        labels={"YearMonth": "Bulan", "Revenue_Jt": "Total Revenue (Juta Rp)"},
        color_discrete_sequence=["#1f77b4"]
    )
    fig_trend.update_layout(hovermode="x unified", xaxis_tickangle=-45)
    st.plotly_chart(fig_trend, use_container_width=True)

    c1, c2 = st.columns(2)

    with c1:
        st.subheader("Total Revenue per Kategori Produk")
        cat_rev["Revenue_Jt"] = cat_rev["TotalPrice"] / 1e6
        cat_rev_sorted = cat_rev.sort_values("Revenue_Jt", ascending=True)
        fig_cat = px.bar(
            cat_rev_sorted,
            x="Revenue_Jt",
            y="Category",
            orientation="h",
            text_auto=",.0f",
            labels={"Revenue_Jt": "Total Revenue (Juta Rp)", "Category": ""},
            color="Revenue_Jt",
            color_continuous_scale="Teal"
        )
        fig_cat.update_layout(coloraxis_showscale=False)
        st.plotly_chart(fig_cat, use_container_width=True)
        st.caption("💡 **Temuan Data Quality:** Kategori 'Belum Terkategori' menyumbang ~Rp 2,82 M (campuran suplemen, obat, susu, hingga alkes) dan direkomendasikan untuk dirapikan di master data.")

    with c2:
        st.subheader("Pola Jam Ramai Transaksi")
        peak_hour = hourly_tx.loc[hourly_tx["TxCount"].idxmax(), "Hour"]
        hourly_tx["Status"] = hourly_tx["Hour"].apply(lambda x: "Jam Puncak" if x == peak_hour else "Normal")
        fig_hour = px.bar(
            hourly_tx,
            x="Hour",
            y="TxCount",
            color="Status",
            color_discrete_map={"Jam Puncak": "#ff7f0e", "Normal": "#2ca02c"},
            labels={"Hour": "Jam Operasional", "TxCount": "Jumlah Invoice Unik"}
        )
        st.plotly_chart(fig_hour, use_container_width=True)

    st.subheader("Riwayat Barang Masuk & Keluar di Apotek")
    fig_stock = px.bar(
        stock_tx.sort_values("Count", ascending=True),
        x="Count",
        y="TxCategory",
        orientation="h",
        text_auto=",",
        labels={"Count": "Jumlah Transaksi", "TxCategory": ""},
        color="Count",
        color_continuous_scale="Magma"
    )
    fig_stock.update_layout(coloraxis_showscale=False)
    st.plotly_chart(fig_stock, use_container_width=True)

# ==================== TAB 2: ANALISIS ABC (PARETO) ====================
with tab2:
    st.subheader("ABC Analysis (Pareto 80/20): Sedikit Produk, Omzet Paling Besar")

    summary_abc = abc.groupby("ABC_Class", as_index=False).agg(
        Jumlah_Obat=("DrugName", "count"),
        Total_Revenue=("TotalPrice", "sum")
    )
    order = ["Kelas A (Top 80% Omzet)", "Kelas B (15% Berikutnya)", "Kelas C (5% Sisa)"]
    summary_abc["ABC_Class"] = pd.Categorical(summary_abc["ABC_Class"], categories=order, ordered=True)
    summary_abc = summary_abc.sort_values("ABC_Class")
    summary_abc["Persen_Obat"] = (summary_abc["Jumlah_Obat"] / summary_abc["Jumlah_Obat"].sum()) * 100
    summary_abc["Persen_Omzet"] = (summary_abc["Total_Revenue"] / summary_abc["Total_Revenue"].sum()) * 100

    col_a, col_b = st.columns(2)
    colors = ["#e74c3c", "#f39c12", "#3498db"]

    with col_a:
        fig_abc_sku = px.bar(
            summary_abc,
            x="ABC_Class",
            y="Persen_Obat",
            text=summary_abc.apply(lambda r: f"{r['Persen_Obat']:.1f}% ({r['Jumlah_Obat']:,} obat)", axis=1),
            color="ABC_Class",
            color_discrete_sequence=colors,
            labels={"ABC_Class": "", "Persen_Obat": "Proporsi Jumlah Produk (%)"},
            title="Proporsi Jumlah Produk (SKU)"
        )
        fig_abc_sku.update_layout(showlegend=False, yaxis_range=[0, 100])
        st.plotly_chart(fig_abc_sku, use_container_width=True)

    with col_b:
        fig_abc_rev = px.bar(
            summary_abc,
            x="ABC_Class",
            y="Persen_Omzet",
            text=summary_abc.apply(lambda r: f"{r['Persen_Omzet']:.1f}% (Rp {r['Total_Revenue']/1e6:,.0f} Jt)", axis=1),
            color="ABC_Class",
            color_discrete_sequence=colors,
            labels={"ABC_Class": "", "Persen_Omzet": "Proporsi Kontribusi Omzet (%)"},
            title="Proporsi Kontribusi Omzet"
        )
        fig_abc_rev.update_layout(showlegend=False, yaxis_range=[0, 100])
        st.plotly_chart(fig_abc_rev, use_container_width=True)

    st.info(
        "**Insight Bisnis:** Hanya **23,5% produk (Kelas A)** yang menggerakkan **80% total omzet**. "
        "Sementara itu, lebih dari setengah jumlah produk (**52,1% di Kelas C**) hanya menyumbang **5% omzet**. "
        "Tim gudang sebaiknya memfokuskan pengawasan stok pada Kelas A dan mengurangi penumpukan modal di Kelas C."
    )

    st.subheader("Cari & Filter Daftar Obat Berdasarkan Kelas ABC")
    selected_class = st.selectbox("Pilih Kelas:", ["Semua"] + order)
    search_query = st.text_input("Cari nama obat (contoh: Sanmol, Simvastatin):")

    filtered_abc = abc.copy()
    if selected_class != "Semua":
        filtered_abc = filtered_abc[filtered_abc["ABC_Class"] == selected_class]
    if search_query:
        filtered_abc = filtered_abc[filtered_abc["DrugName"].str.contains(search_query, case=False, na=False)]

    display_df = filtered_abc[["DrugName", "ABC_Class", "TotalPrice", "Pct", "CumPct"]].copy()
    display_df["TotalPrice"] = (display_df["TotalPrice"] / 1e6).round(2)
    display_df.columns = ["Nama Obat", "Kelas ABC", "Omzet (Juta Rp)", "Kontribusi (%)", "Kumulatif (%)"]
    st.dataframe(display_df.head(50), use_container_width=True, hide_index=True)

# ==================== TAB 3: RISIKO STOK KOSONG ====================
with tab3:
    st.subheader("Top 10 Obat Kelas A yang Paling Sering Habis Stoknya (Stok = 0)")
    top_n = st.slider("Tampilkan berapa obat teratas?", min_value=5, max_value=20, value=10)
    top_stockout = stockout.head(top_n).sort_values("Frekuensi_Kosong", ascending=True)

    fig_so = px.bar(
        top_stockout,
        x="Frekuensi_Kosong",
        y="DrugName",
        orientation="h",
        text_auto=True,
        color="Frekuensi_Kosong",
        color_continuous_scale="Reds",
        labels={"Frekuensi_Kosong": "Frekuensi Tercatat Kosong (kali)", "DrugName": ""}
    )
    fig_so.update_layout(coloraxis_showscale=False)
    st.plotly_chart(fig_so, use_container_width=True)

    st.warning(
        f"**Rekomendasi Aksi:** Sebanyak **{produk_a_kosong} dari {len(kelas_a)} obat Kelas A (~99%)** pernah mengalami kekosongan stok "
        f"dengan total **{total_stockout:,} kejadian**. Perlu penerapan **safety stock** lebih tinggi dan *reorder point* otomatis "
        "khusus untuk produk *fast-moving* (seperti Sanmol Syr, Simvastatin, dan Omeprazole) agar tidak kehilangan potensi penjualan."
    )