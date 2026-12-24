import streamlit as st
import pandas as pd
import plotly.express as px

# --- KONFIGURASI HALAMAN ---
st.set_page_config(
    page_title="Analisis Penjualan & Prioritas Stok Apotek",
    page_icon="💊",
    layout="wide"
)

# --- CUSTOM CSS (FRESH CLINICAL EMERALD & SKY + FONT INTER) ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    .stApp {
        background-color: #f8fafc;
    }
    .block-container {
        max-width: 1180px;
        padding-top: 2.2rem;
        padding-bottom: 2.5rem;
    }
    /* Styling KPI Card dengan Icon Box */
    .kpi-card {
        background-color: #ffffff;
        border-radius: 12px;
        padding: 18px 20px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
        border: 1px solid #e2e8f0;
        border-top: 4px solid #10b981;
        height: 100%;
    }
    .kpi-card.accent {
        border-top-color: #0ea5e9;
    }
    .kpi-card.danger {
        border-top-color: #f43f5e;
    }
    .kpi-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 8px;
    }
    .kpi-title {
        font-size: 0.75rem;
        color: #64748b;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .kpi-icon {
        width: 34px;
        height: 34px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        background-color: #ecfdf5;
        color: #059669;
    }
    .kpi-icon.accent {
        background-color: #f0f9ff;
        color: #0284c7;
    }
    .kpi-icon.danger {
        background-color: #fff1f2;
        color: #e11d48;
    }
    .kpi-value {
        font-size: 1.7rem;
        font-weight: 700;
        color: #0f172a;
        margin: 0;
        line-height: 1.2;
        letter-spacing: -0.5px;
    }
    .kpi-sub {
        font-size: 0.8rem;
        color: #64748b;
        margin-top: 6px;
    }
    .kpi-sub.danger-text {
        color: #e11d48;
        font-weight: 600;
    }
    /* Card pembungkus grafik */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #ffffff;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
        border: 1px solid #e2e8f0 !important;
        padding: 16px;
    }
    /* Mempercantik Tabs navigasi */
    button[data-baseweb="tab"] {
        font-size: 0.92rem !important;
        font-weight: 600 !important;
        padding: 10px 18px !important;
        color: #64748b !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        color: #059669 !important;
    }
    /* Footer tipis */
    .dashboard-footer {
        text-align: center;
        color: #94a3b8;
        font-size: 0.8rem;
        margin-top: 2rem;
        padding-top: 1rem;
        border-top: 1px solid #e2e8f0;
    }
</style>
""", unsafe_allow_html=True)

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

# --- HITUNG METRIK UTAMA ---
total_revenue_m = monthly_rev["TotalPrice"].sum() / 1e9
total_produk = len(abc)
kelas_a = abc[abc["ABC_Class"].str.contains("Kelas A")]
total_stockout = stockout["Frekuensi_Kosong"].sum()
produk_a_kosong = len(stockout)

# --- HEADER UTAMA ---
st.markdown("## 💊 Dashboard Analisis Penjualan & Prioritas Stok Apotek")
st.markdown(
    "Studi kasus data transaksi apotek ritel (2023–2025) dengan fokus pada **optimasi stok produk prioritas** "
    "dan **deteksi risiko kekosongan barang (*stockout*)**."
)
st.write("")

# --- KPI CARDS DENGAN SVG ICON ---
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-header">
            <div class="kpi-title">Total Revenue</div>
            <div class="kpi-icon">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="1" x2="12" y2="23"></line><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>
            </div>
        </div>
        <div class="kpi-value">Rp {total_revenue_m:,.2f} M</div>
        <div class="kpi-sub">Periode 2023–2025</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="kpi-card accent">
        <div class="kpi-header">
            <div class="kpi-title">Total Jenis Produk</div>
            <div class="kpi-icon accent">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"></path><polyline points="3.27 6.96 12 12.01 20.73 6.96"></polyline><line x1="12" y1="22.08" x2="12" y2="12"></line></svg>
            </div>
        </div>
        <div class="kpi-value">{total_produk:,}</div>
        <div class="kpi-sub">Obat & produk kesehatan</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-header">
            <div class="kpi-title">Produk Kelas A</div>
            <div class="kpi-icon">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 6 13.5 15.5 8.5 10.5 1 18"></polyline><polyline points="17 6 23 6 23 12"></polyline></svg>
            </div>
        </div>
        <div class="kpi-value">{len(kelas_a):,} Produk</div>
        <div class="kpi-sub">{len(kelas_a)/total_produk*100:.1f}% jenis produk → 80% omzet</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="kpi-card danger">
        <div class="kpi-header">
            <div class="kpi-title">Stok Kosong (Kelas A)</div>
            <div class="kpi-icon danger">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path><line x1="12" y1="9" x2="12" y2="13"></line><line x1="12" y1="17" x2="12.01" y2="17"></line></svg>
            </div>
        </div>
        <div class="kpi-value">{total_stockout:,}x</div>
        <div class="kpi-sub danger-text">{produk_a_kosong} dari {len(kelas_a)} produk pernah kosong</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# --- TABS NAVIGASI ---
tab1, tab2, tab3 = st.tabs([
    ":material/dashboard: Ringkasan Bisnis",
    ":material/bar_chart: Analisis ABC (Pareto)",
    ":material/warning: Risiko Stok Kosong"
])

# ==================== TAB 1: RINGKASAN BISNIS ====================
with tab1:
    with st.container(border=True):
        st.markdown("#### :material/show_chart: Tren Penjualan Bulanan (2023–2025)")
        monthly_rev["Revenue_Jt"] = monthly_rev["TotalPrice"] / 1e6
        fig_trend = px.area(
            monthly_rev,
            x="YearMonth",
            y="Revenue_Jt",
            markers=True,
            labels={"YearMonth": "", "Revenue_Jt": "Revenue (Juta Rp)"},
            color_discrete_sequence=["#10b981"]
        )
        fig_trend.update_layout(
            height=300,
            margin=dict(l=10, r=10, t=10, b=10),
            hovermode="x unified",
            xaxis_tickangle=-30,
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            yaxis_gridcolor="#f1f5f9",
            font_family="Inter"
        )
        st.plotly_chart(fig_trend, use_container_width=True)

    c1, c2 = st.columns(2)

    with c1:
        with st.container(border=True):
            st.markdown("#### :material/category: Total Revenue per Kategori")
            cat_rev["Revenue_Jt"] = cat_rev["TotalPrice"] / 1e6
            cat_rev_sorted = cat_rev.sort_values("Revenue_Jt", ascending=True)
            fig_cat = px.bar(
                cat_rev_sorted,
                x="Revenue_Jt",
                y="Category",
                orientation="h",
                text_auto=",.0f",
                labels={"Revenue_Jt": "Revenue (Juta Rp)", "Category": ""},
                color="Revenue_Jt",
                color_continuous_scale=["#a7f3d0", "#059669"]
            )
            fig_cat.update_layout(
                height=320,
                margin=dict(l=10, r=10, t=10, b=10),
                coloraxis_showscale=False,
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                xaxis_gridcolor="#f1f5f9",
                font_family="Inter"
            )
            st.plotly_chart(fig_cat, use_container_width=True)
            st.caption("Catatan: Kategori *Belum Terkategori* (~Rp 2,82 M) direkomendasikan untuk dirapikan di master data.")

    with c2:
        with st.container(border=True):
            st.markdown("#### :material/schedule: Pola Jam Ramai Transaksi")
            peak_hour = hourly_tx.loc[hourly_tx["TxCount"].idxmax(), "Hour"]
            hourly_tx["Status"] = hourly_tx["Hour"].apply(lambda x: "Jam Puncak" if x == peak_hour else "Normal")
            fig_hour = px.bar(
                hourly_tx,
                x="Hour",
                y="TxCount",
                color="Status",
                color_discrete_map={"Jam Puncak": "#f59e0b", "Normal": "#38bdf8"},
                labels={"Hour": "Jam Operasional", "TxCount": "Jumlah Invoice"}
            )
            fig_hour.update_layout(
                height=320,
                margin=dict(l=10, r=10, t=10, b=10),
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, title=None),
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                yaxis_gridcolor="#f1f5f9",
                font_family="Inter"
            )
            st.plotly_chart(fig_hour, use_container_width=True)
            st.caption(f"Puncak transaksi terjadi pada jam **{peak_hour}:00**.")

    with st.container(border=True):
        st.markdown("#### :material/swap_horiz: Riwayat Barang Masuk & Keluar di Apotek")
        fig_stock = px.bar(
            stock_tx.sort_values("Count", ascending=True),
            x="Count",
            y="TxCategory",
            orientation="h",
            text_auto=",",
            labels={"Count": "Jumlah Transaksi", "TxCategory": ""},
            color_discrete_sequence=["#0ea5e9"]
        )
        fig_stock.update_layout(
            height=260,
            margin=dict(l=10, r=10, t=10, b=10),
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            xaxis_gridcolor="#f1f5f9",
            font_family="Inter"
        )
        st.plotly_chart(fig_stock, use_container_width=True)

# ==================== TAB 2: ANALISIS ABC (PARETO) ====================
with tab2:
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
    colors = ["#10b981", "#0ea5e9", "#cbd5e1"]

    with col_a:
        with st.container(border=True):
            st.markdown("#### :material/inventory_2: Proporsi Jumlah Jenis Produk")
            fig_abc_sku = px.bar(
                summary_abc,
                x="ABC_Class",
                y="Persen_Obat",
                text=summary_abc.apply(lambda r: f"{r['Persen_Obat']:.1f}% ({r['Jumlah_Obat']:,})", axis=1),
                color="ABC_Class",
                color_discrete_sequence=colors,
                labels={"ABC_Class": "", "Persen_Obat": "% Jenis Produk"}
            )
            fig_abc_sku.update_layout(
                height=300,
                margin=dict(l=10, r=10, t=10, b=10),
                showlegend=False,
                yaxis_range=[0, 100],
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                yaxis_gridcolor="#f1f5f9",
                font_family="Inter"
            )
            st.plotly_chart(fig_abc_sku, use_container_width=True)

    with col_b:
        with st.container(border=True):
            st.markdown("#### :material/payments: Proporsi Kontribusi Omzet")
            fig_abc_rev = px.bar(
                summary_abc,
                x="ABC_Class",
                y="Persen_Omzet",
                text=summary_abc.apply(lambda r: f"{r['Persen_Omzet']:.1f}% (Rp {r['Total_Revenue']/1e6:,.0f} Jt)", axis=1),
                color="ABC_Class",
                color_discrete_sequence=colors,
                labels={"ABC_Class": "", "Persen_Omzet": "% Omzet"}
            )
            fig_abc_rev.update_layout(
                height=300,
                margin=dict(l=10, r=10, t=10, b=10),
                showlegend=False,
                yaxis_range=[0, 100],
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                yaxis_gridcolor="#f1f5f9",
                font_family="Inter"
            )
            st.plotly_chart(fig_abc_rev, use_container_width=True)

    st.info(
        "**Insight Bisnis:** Hanya **23,5% jenis produk (Kelas A)** yang menggerakkan **80% total omzet**. "
        "Sementara itu, lebih dari setengah jumlah produk (**52,1% di Kelas C**) hanya menyumbang **5% omzet**. "
        "Tim gudang sebaiknya memfokuskan pengawasan stok pada Kelas A dan mengurangi penumpukan modal di Kelas C.",
        icon=":material/lightbulb:"
    )

    with st.container(border=True):
        st.markdown("#### :material/search: Cari & Filter Daftar Obat Berdasarkan Kelas ABC")
        f1, f2 = st.columns([1, 2])
        with f1:
            selected_class = st.selectbox("Pilih Kelas:", ["Semua"] + order)
        with f2:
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
    with st.container(border=True):
        st.markdown("#### :material/report_problem: Top Produk Kelas A yang Paling Sering Habis Stoknya (Stok = 0)")
        top_n = st.slider("Tampilkan berapa produk teratas?", min_value=5, max_value=20, value=10)
        top_stockout = stockout.head(top_n).sort_values("Frekuensi_Kosong", ascending=True)

        fig_so = px.bar(
            top_stockout,
            x="Frekuensi_Kosong",
            y="DrugName",
            orientation="h",
            text_auto=True,
            color="Frekuensi_Kosong",
            color_continuous_scale=["#fecdd3", "#e11d48"],
            labels={"Frekuensi_Kosong": "Frekuensi Tercatat Kosong (kali)", "DrugName": ""}
        )
        fig_so.update_layout(
            height=420,
            margin=dict(l=10, r=10, t=10, b=10),
            coloraxis_showscale=False,
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            xaxis_gridcolor="#f1f5f9",
            font_family="Inter"
        )
        st.plotly_chart(fig_so, use_container_width=True)

    st.warning(
        f"**Rekomendasi Aksi:** Sebanyak **{produk_a_kosong} dari {len(kelas_a)} produk Kelas A (~99%)** pernah mengalami kekosongan stok "
        f"dengan total **{total_stockout:,} kejadian**. Perlu penerapan **safety stock** lebih tinggi dan *reorder point* otomatis "
        "khusus untuk produk *fast-moving* (seperti Sanmol Syr, Simvastatin, dan Omeprazole) agar tidak kehilangan potensi penjualan.",
        icon=":material/priority_high:"
    )

# --- FOOTER ---
st.markdown(
    '<div class="dashboard-footer">Portfolio Analisis Data Apotek Ritel (IRPD 2023–2025) &bull; Dibuat dengan Python, Pandas, Plotly &amp; Streamlit</div>',
    unsafe_allow_html=True
)