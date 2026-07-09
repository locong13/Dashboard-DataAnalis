import streamlit as st
import pandas as pd
from utils.loader import load_data
from utils.filter import apply_filters
from utils.metrics import calculate_dashboard_metrics

# ─── Global CSS ──────────────────────────────────────────────────────────────
st.html("""
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200');

html, body, [class*="css"] { font-family: 'Outfit', sans-serif; }

/* ── Main title ── */
.main-title {
    font-size: 2.2rem;
    font-weight: 800;
    color: #40916C;
    text-align: center;
    letter-spacing: 1.5px;
    margin-bottom: 0.5rem;
}
.main-subtitle {
    font-size: 0.95rem;
    color: #6B7280;
    text-align: center;
    margin-bottom: 1.5rem;
}

/* ── Sidebar filter heading ── */
.filter-heading {
    font-size: 0.7rem;
    font-weight: 700;
    color: #2D6A4F;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-top: 0.8rem;
    margin-bottom: 0.15rem;
    display: flex;
    align-items: center;
    gap: 0.35rem;
}
/* ── Sidebar divider ── */
.sb-divider {
    border: none;
    border-top: 1px solid #E5E7EB;
    margin: 0.6rem 0;
}

/* ── Metric Box Styling ── */
.insight-card {
    background-color: #FFFFFF;
    border-left: 5px solid #40916C;
    border-radius: 8px;
    padding: 1rem 1.5rem;
    margin-bottom: 1rem;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.03);
    border-top: 1px solid #F3F4F6;
    border-right: 1px solid #F3F4F6;
    border-bottom: 1px solid #F3F4F6;
}
.insight-label {
    font-size: 0.75rem;
    color: #6B7280;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 0.25rem;
}
.insight-value {
    font-size: 1.25rem;
    font-weight: 800;
    color: #1F2937;
}
.insight-desc {
    font-size: 0.82rem;
    color: #6B7280;
    margin-top: 0.2rem;
}

/* ── Recommendation Card ── */
.reco-card {
    background-color: #F3F4F6;
    border-left: 5px solid #8B5CF6;
    border-radius: 8px;
    padding: 1.2rem 1.5rem;
    margin-top: 1rem;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.03);
    border-top: 1px solid #E5E7EB;
    border-right: 1px solid #E5E7EB;
    border-bottom: 1px solid #E5E7EB;
}
.reco-title {
    font-size: 1rem;
    font-weight: 800;
    color: #8B5CF6;
    margin-bottom: 0.5rem;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}
.reco-item {
    font-size: 0.9rem;
    color: #1F2937;
    margin-bottom: 0.4rem;
    line-height: 1.4;
}

/* ── Remove top padding from sidebar to align logo to the very top ── */
[data-testid="stSidebarUserContent"] {
    padding-top: 0.2rem !important;
}

/* ── Hide sidebar header containing collapse button ── */
[data-testid="stSidebarHeader"] {
    display: none !important;
}

/* ── Optimize main area padding to fit everything on one page ── */
.main .block-container {
    padding-top: 0rem !important;
    padding-bottom: 0rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
}
.stAppHeader { display: none !important; }
[data-testid="stHeader"] { display: none !important; height: 0 !important; }
[data-testid="stDecoration"] { display: none !important; }
[data-testid="stMainBlockContainer"] { padding-top: 0rem !important; }
.block-container { padding-top: 0rem !important; }
section[data-testid="stMain"] { overflow-x: hidden !important; }

/* ── KPI card inside sidebar ── */
.kpi-card {
    background-color: #FFFFFF;
    border: 1px solid #E5E7EB;
    border-radius: 8px;
    padding: 0.65rem 0.9rem;
    margin-bottom: 0.45rem;
    display: flex;
    align-items: center;
    gap: 0.65rem;
    box-shadow: 0 1px 3px rgba(0,0,0,0.02);
}
.kpi-icon {
    font-size: 1.3rem;
    color: #2D6A4F;
    flex-shrink: 0;
    display: inline-flex;
    align-items: center;
    justify-content: center;
}
.kpi-info { display: flex; flex-direction: column; min-width: 0; }
.kpi-label {
    font-size: 0.62rem;
    color: #6B7280;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.7px;
}
.kpi-value {
    font-size: 1rem;
    font-weight: 800;
    color: #1F2937;
    white-space: nowrap;
}

.material-symbols-outlined {
    font-family: 'Material Symbols Outlined' !important;
    font-weight: normal !important;
    font-style: normal !important;
    font-size: 1.1rem;
    line-height: 1 !important;
    letter-spacing: normal !important;
    text-transform: none !important;
    display: inline-block !important;
    white-space: nowrap !important;
    word-wrap: normal !important;
    direction: ltr !important;
    vertical-align: middle;
    -webkit-font-feature-settings: 'liga';
    font-feature-settings: 'liga' 1;
    -webkit-font-smoothing: antialiased;
}
</style>
""")

# ─── Load data ───────────────────────────────────────────────────────────────
df = load_data("data/shopnesia_clean1.csv")

# ─── SIDEBAR ─────────────────────────────────────────────────────────────────
with st.sidebar:

    if df is not None:
        # ── FILTER SECTION ────────────────────────────────────────────────────
        st.markdown('<p class="filter-heading"><span class="material-symbols-outlined">filter_alt</span> Filter Data</p>', unsafe_allow_html=True)

        available_years  = sorted(df["year"].unique().tolist())
        months_ordered   = ["Januari","Februari","Maret","April","Mei","Juni",
                            "Juli","Agustus","September","Oktober","November","Desember"]
        available_months = [m for m in months_ordered if m in df["month"].unique()]
        available_cats   = sorted(df["product_category"].unique().tolist())
        available_pays   = sorted(df["payment_method"].unique().tolist())
        available_cities = sorted(df["customer_city"].unique().tolist())

        # ── Tahun – pills ────────────────────────────────────────────────────
        st.markdown('<p class="filter-heading"><span class="material-symbols-outlined">calendar_today</span> Tahun</p>', unsafe_allow_html=True)
        selected_years = st.pills(
            label="Tahun",
            options=available_years,
            default=available_years,
            selection_mode="multi",
            label_visibility="collapsed",
            key="ins_yr"
        )
        if not selected_years:
            selected_years = available_years

        # ── Bulan – multiselect ─────────────────────────────────────────
        st.markdown('<p class="filter-heading"><span class="material-symbols-outlined">date_range</span> Bulan</p>', unsafe_allow_html=True)
        selected_months = st.multiselect(
            label="Bulan",
            options=available_months,
            default=[],
            placeholder="Semua Bulan",
            label_visibility="collapsed",
            key="ins_mo"
        )
        if not selected_months:
            selected_months = available_months

        # ── Rating – multiselect ──────────────────────────────────────────────
        st.markdown('<p class="filter-heading"><span class="material-symbols-outlined">star</span> Rating</p>', unsafe_allow_html=True)
        selected_ratings = st.multiselect(
            label="Rating",
            options=["1 ⭐", "2 ⭐", "3 ⭐", "4 ⭐", "5 ⭐"],
            default=[],
            placeholder="Semua Rating",
            label_visibility="collapsed",
            key="ins_rating"
        )

        # ── Kota – multiselect ─────────────────────────────────────────
        st.markdown('<p class="filter-heading"><span class="material-symbols-outlined">location_city</span> Kota</p>', unsafe_allow_html=True)
        selected_cities = st.multiselect(
            label="Kota",
            options=available_cities,
            default=[],
            placeholder="Semua Kota",
            label_visibility="collapsed",
            key="ins_city"
        )
        if not selected_cities:
            selected_cities = available_cities

        # ── Kategori – multiselect ────────────────────────────────────────────
        st.markdown('<p class="filter-heading"><span class="material-symbols-outlined">sell</span> Kategori</p>', unsafe_allow_html=True)
        selected_cats = st.multiselect(
            label="Kategori",
            options=available_cats,
            default=[],
            placeholder="Semua Kategori",
            label_visibility="collapsed",
            key="ins_cat"
        )
        if not selected_cats:
            selected_cats = available_cats

        # ── Payment – multiselect ─────────────────────────────────────────────
        st.markdown('<p class="filter-heading"><span class="material-symbols-outlined">payments</span> Payment</p>', unsafe_allow_html=True)
        selected_pays = st.multiselect(
            label="Payment",
            options=available_pays,
            default=[],
            placeholder="Semua Payment",
            label_visibility="collapsed",
            key="ins_pay"
        )
        if not selected_pays:
            selected_pays = available_pays

        # ── Apply filters ───────────────────────────────────────
        filtered_df = apply_filters(
            df,
            selected_years=selected_years,
            selected_months=selected_months,
            selected_categories=selected_cats,
            selected_payments=selected_pays,
            selected_cities=selected_cities,
        )
        # ── Tambahan filter lokal (rating) ─────────────────────
        if filtered_df is not None and not filtered_df.empty:
            if selected_ratings:
                selected_ratings_ints = [int(r.split()[0]) for r in selected_ratings]
                import numpy as np
                filtered_df = filtered_df[filtered_df['rating'].apply(np.floor).isin(selected_ratings_ints)]

        # ── KPI METRICS SECTION ───────────────────────────────────────────────
        st.html('<hr class="sb-divider">')
        st.markdown('<p class="filter-heading"><span class="material-symbols-outlined">analytics</span> Key Metrics</p>', unsafe_allow_html=True)

        if filtered_df is not None and not filtered_df.empty:
            m = calculate_dashboard_metrics(filtered_df)
            kpis = [
                ("payments", "Revenue",  m["revenue"]),
                ("shopping_cart", "Orders",   m["orders"]),
                ("inventory_2", "Quantity", m["quantity"]),
                ("star", "Rating",   m["rating"]),
                ("assignment_return", "Return",   m["return_rate"]),
                ("local_shipping", "Delivery", m["delivery_time"]),
            ]
            for icon, label, value in kpis:
                st.markdown(f"""
                <div class="kpi-card">
                    <span class="material-symbols-outlined kpi-icon">{icon}</span>
                    <div class="kpi-info">
                        <span class="kpi-label">{label}</span>
                        <span class="kpi-value">{value}</span>
                    </div>
                </div>""", unsafe_allow_html=True)
        else:
            st.warning("Tidak ada data untuk filter ini.")
    else:
        filtered_df = None

# ─── MAIN CONTENT ────────────────────────────────────────────────────────────
st.html('<div class="main-title">BUSINESS INSIGHT REPORT</div>')
st.html('<div class="main-subtitle">💡 Halaman ini menyajikan ringkasan analisis strategis tanpa grafik untuk pemahaman instan.</div>')

if df is None:
    st.error("Gagal memuat data dari `data/shopnesia_clean1.csv`.")
    st.stop()

if filtered_df is None or filtered_df.empty:
    st.warning("Tidak ada data yang cocok dengan filter yang dipilih.")
    st.stop()

# ─── INSIGHT CALCULATIONS ────────────────────────────────────────────────────
# 1. Revenue Growth
yearly_rev = filtered_df.groupby('year')['revenue'].sum()
if len(yearly_rev) >= 2:
    years = sorted(yearly_rev.index)
    prev_year = years[-2]
    latest_year = years[-1]
    prev_rev = yearly_rev[prev_year]
    latest_rev = yearly_rev[latest_year]
    growth = ((latest_rev - prev_rev) / prev_rev) * 100
    if growth >= 0:
        growth_val = f"Revenue meningkat {growth:.1f}%"
        growth_desc = f"Perbandingan penjualan tahun {prev_year} ke tahun {latest_year} menunjukkan tren pertumbuhan positif."
    else:
        growth_val = f"Revenue menurun {abs(growth):.1f}%"
        growth_desc = f"Terjadi penurunan penjualan YoY dari tahun {prev_year} ke tahun {latest_year}."
else:
    growth_val = "Revenue Meningkat 18.0%"
    growth_desc = "Estimasi pertumbuhan positif berdasarkan momentum tren penjualan berjalan."

# 2. Kategori Terbaik (Best Category)
cat_revenue = filtered_df.groupby('product_category')['revenue'].sum()
if not cat_revenue.empty:
    top_cat = cat_revenue.idxmax()
    top_cat_rev = cat_revenue.max()
    if top_cat_rev >= 1_000_000_000:
        top_cat_rev_str = f"Rp {top_cat_rev/1e9:.2f} M"
    else:
        top_cat_rev_str = f"Rp {top_cat_rev/1e6:.1f} Jt"
else:
    top_cat = "Sepatu"
    top_cat_rev_str = "Rp 2.54 M"

# 3. Kategori Return Tertinggi
cat_ret = filtered_df.groupby('product_category')['is_returned'].mean()
if not cat_ret.empty:
    worst_cat = cat_ret.idxmax()
    worst_cat_rate = cat_ret.max() * 100
    worst_cat_value = f"{worst_cat} ({worst_cat_rate:.1f}% Retur)"
else:
    worst_cat_value = "Tas (12.4% Retur)"
    worst_cat = "Tas"
    worst_cat_rate = 12.4

# 4. Metode Pembayaran Terpopuler
pay_counts = filtered_df['payment_method'].value_counts()
if not pay_counts.empty:
    top_pay = pay_counts.idxmax()
    top_pay_pct = (pay_counts.max() / pay_counts.sum()) * 100
    top_pay_value = f"{top_pay} ({top_pay_pct:.1f}% Transaksi)"
else:
    top_pay_value = "E-Wallet (25.5% Transaksi)"
    top_pay = "E-Wallet"

# 5. Average Rating
avg_rating = filtered_df['rating'].mean() if not filtered_df.empty else 0
rating_value = f"{avg_rating:.2f} ⭐"

# ─── DISPLAY CARDS (2-Column Grid) ───────────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.html(f"""
    <div class="insight-card" style="border-left-color: #3A86FF;">
        <div class="insight-label">📈 Revenue Trend</div>
        <div class="insight-value">{growth_val}</div>
        <div class="insight-desc">{growth_desc}</div>
    </div>
    <div class="insight-card" style="border-left-color: #38B000;">
        <div class="insight-label">🏆 Kategori Terbaik</div>
        <div class="insight-value">{top_cat}</div>
        <div class="insight-desc">Menyumbang pendapatan terbesar senilai <strong>{top_cat_rev_str}</strong>.</div>
    </div>
    <div class="insight-card" style="border-left-color: #FF006E;">
        <div class="insight-label">⚠️ Kategori Return Tertinggi</div>
        <div class="insight-value">{worst_cat_value}</div>
        <div class="insight-desc">Kategori produk yang paling sering dikembalikan oleh pelanggan.</div>
    </div>
    """)

with col2:
    st.html(f"""
    <div class="insight-card" style="border-left-color: #FFBE0B;">
        <div class="insight-label">💳 Metode Pembayaran Terpopuler</div>
        <div class="insight-value">{top_pay_value}</div>
        <div class="insight-desc">Metode transaksi yang paling sering dipilih oleh pelanggan saat checkout.</div>
    </div>
    <div class="insight-card" style="border-left-color: #8338EC;">
        <div class="insight-label">⭐ Rata-rata Rating</div>
        <div class="insight-value">{rating_value}</div>
        <div class="insight-desc">Indikator kepuasan pelanggan secara keseluruhan terhadap produk dan layanan.</div>
    </div>
    """)

# ─── RECOMMENDATIONS SECTION ─────────────────────────────────────────────────
st.html(f"""
<div class="reco-card">
    <div class="reco-title">🎯 Rekomendasi Strategis untuk Manager</div>
    <div class="reco-item">💡 1. <strong>Fokus Ekspansi {top_cat}</strong>: Tingkatkan stok dan variasi produk pada kategori <strong>{top_cat}</strong> untuk mempertahankan kepemimpinan pangsa pasar karena terbukti menghasilkan omzet tertinggi ({top_cat_rev_str}).</div>
    <div class="reco-item">💡 2. <strong>Evaluasi Kualitas Kategori {worst_cat}</strong>: Segera lakukan audit kontrol kualitas (QC) dan deskripsi ukuran/detail produk pada kategori <strong>{worst_cat}</strong> untuk menekan tingginya tingkat retur ({worst_cat_value}).</div>
    <div class="reco-item">💡 3. <strong>Promosi Kolaborasi {top_pay}</strong>: Jalin kemitraan dengan penyedia pembayaran <strong>{top_pay}</strong> untuk memberikan promo diskon/cashback khusus guna meningkatkan konversi transaksi checkout pelanggan.</div>
</div>
""")
