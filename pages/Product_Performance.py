import streamlit as st
import pandas as pd
from utils.loader import load_data
from utils.filter import apply_filters
from utils.metrics import calculate_dashboard_metrics
from utils.charts import (
    create_price_distribution_chart,
    create_quantity_sold_by_category_chart
)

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
    margin-bottom: 1.2rem;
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

/* ── KPI cards for top row ── */
.product-kpi-card {
    background-color: #FFFFFF;
    border: 1px solid #E5E7EB;
    border-radius: 12px;
    padding: 1rem 1.5rem;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    margin-bottom: 1rem;
    text-align: center;
}
.product-kpi-label {
    font-size: 0.8rem;
    color: #6B7280;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    margin-bottom: 0.3rem;
}
.product-kpi-value {
    font-size: 1.4rem;
    font-weight: 800;
    color: #40916C;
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
            key="prod_yr"
        )
        if not selected_years:
            selected_years = available_years

        # ── Bulan – multiselect ───────────────────────────────────────────────
        st.markdown('<p class="filter-heading"><span class="material-symbols-outlined">date_range</span> Bulan</p>', unsafe_allow_html=True)
        selected_months = st.multiselect(
            label="Bulan",
            options=available_months,
            default=[],
            placeholder="Semua Bulan",
            label_visibility="collapsed",
            key="prod_mo"
        )
        if not selected_months:
            selected_months = available_months

        # ── Kota – multiselect ─────────────────────────────────────────────────
        st.markdown('<p class="filter-heading"><span class="material-symbols-outlined">location_city</span> Kota</p>', unsafe_allow_html=True)
        selected_cities = st.multiselect(
            label="Kota",
            options=available_cities,
            default=[],
            placeholder="Semua Kota",
            label_visibility="collapsed",
            key="prod_city"
        )
        if not selected_cities:
            selected_cities = available_cities

        # ── Kategori – multiselect ─────────────────────────────────────────────
        st.markdown('<p class="filter-heading"><span class="material-symbols-outlined">sell</span> Kategori</p>', unsafe_allow_html=True)
        selected_cats = st.multiselect(
            label="Kategori",
            options=available_cats,
            default=[],
            placeholder="Semua Kategori",
            label_visibility="collapsed",
            key="prod_cat"
        )
        if not selected_cats:
            selected_cats = available_cats

        # ── Payment – multiselect ──────────────────────────────────────────────
        st.markdown('<p class="filter-heading"><span class="material-symbols-outlined">payments</span> Payment</p>', unsafe_allow_html=True)
        selected_pays = st.multiselect(
            label="Payment",
            options=available_pays,
            default=[],
            placeholder="Semua Payment",
            label_visibility="collapsed",
            key="prod_pay"
        )
        if not selected_pays:
            selected_pays = available_pays

        # ── Apply filters ────────────────────────────────────────────────────
        filtered_df = apply_filters(
            df,
            selected_years=selected_years,
            selected_months=selected_months,
            selected_categories=selected_cats,
            selected_payments=selected_pays,
            selected_cities=selected_cities,
        )

        # ── KPI METRICS SECTION ───────────────────────────────────────────────
        st.html('<hr class="sb-divider">')
        st.markdown('<p class="filter-heading"><span class="material-symbols-outlined">analytics</span> Key Metrics</p>', unsafe_allow_html=True)

        if not filtered_df.empty:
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
st.html('<div class="main-title">PRODUCT PERFORMANCE ANALYSIS</div>')

if df is None:
    st.error("Gagal memuat data dari `data/shopnesia_clean1.csv`.")
    st.stop()

if filtered_df is None or filtered_df.empty:
    st.warning("Tidak ada data yang cocok dengan filter yang dipilih.")
    st.stop()

# ── KPI Row: Top Selling Category, Top Revenue Category, Average Price ──────
col_kpi1, col_kpi2, col_kpi3 = st.columns(3)

with col_kpi1:
    # Top Selling Category (by quantity sum)
    cat_qty = filtered_df.groupby('product_category')['quantity'].sum()
    if not cat_qty.empty:
        top_sell_cat = cat_qty.idxmax()
        top_sell_qty = cat_qty.max()
        top_sell_value = f"{top_sell_cat} ({top_sell_qty:,} Qty)"
    else:
        top_sell_value = "N/A"
        
    st.html(f"""
    <div class="product-kpi-card">
        <div class="product-kpi-label">Top Selling Category</div>
        <div class="product-kpi-value">{top_sell_value}</div>
    </div>
    """)

with col_kpi2:
    # Top Revenue Category calculation
    cat_revenue = filtered_df.groupby('product_category')['revenue'].sum()
    if not cat_revenue.empty:
        top_cat = cat_revenue.idxmax()
        top_cat_rev = cat_revenue.max()
        if top_cat_rev >= 1_000_000_000:
            top_cat_rev_str = f"Rp {top_cat_rev/1e9:.2f} M"
        else:
            top_cat_rev_str = f"Rp {top_cat_rev/1e6:.1f} Jt"
        top_cat_value = f"{top_cat} ({top_cat_rev_str})"
    else:
        top_cat_value = "N/A"
        
    st.html(f"""
    <div class="product-kpi-card">
        <div class="product-kpi-label">Top Revenue Category</div>
        <div class="product-kpi-value">{top_cat_value}</div>
    </div>
    """)

with col_kpi3:
    # Average Price calculation (based on final_price)
    avg_price = filtered_df['final_price'].mean() if not filtered_df.empty else 0
    avg_price_value = f"Rp {avg_price:,.0f}"
    
    st.html(f"""
    <div class="product-kpi-card">
        <div class="product-kpi-label">Average Price</div>
        <div class="product-kpi-value">{avg_price_value}</div>
    </div>
    """)

# ── Row 1: Price Distribution (1/2) & Quantity Sold by Category (1/2) ────────
col_r1_1, col_r1_2 = st.columns(2)
with col_r1_1:
    st.plotly_chart(create_price_distribution_chart(filtered_df), width='stretch')
with col_r1_2:
    st.plotly_chart(create_quantity_sold_by_category_chart(filtered_df), width='stretch')
