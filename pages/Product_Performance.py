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

/* ── True Glassmorphism Design System ── */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #EBF5FB 0%, #E8F8F5 100%) !important;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #F4FBF7 0%, #E8F5E9 100%) !important;
    border-right: 1px solid rgba(255, 255, 255, 0.4) !important;
}

/* ── KPI card inside sidebar ── */
.kpi-card {
    background: rgba(255, 255, 255, 0.45) !important;
    backdrop-filter: blur(12px) !important;
    -webkit-backdrop-filter: blur(12px) !important;
    border: 1px solid rgba(255, 255, 255, 0.5) !important;
    border-radius: 12px !important;
    padding: 0.75rem 0.95rem !important;
    margin-bottom: 0.55rem !important;
    display: flex !important;
    align-items: center !important;
    gap: 0.65rem !important;
    box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.04) !important;
    transition: transform 0.2s ease, box-shadow 0.2s ease !important;
}
.kpi-card:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 12px 40px 0 rgba(31, 38, 135, 0.08) !important;
}

@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');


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
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.75) 0%, rgba(240, 253, 244, 0.4) 100%);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.5);
    border-radius: 10px;
    padding: 0.7rem 0.9rem;
    margin-bottom: 0.5rem;
    display: flex;
    align-items: center;
    gap: 0.65rem;
    box-shadow: 0 4px 15px 0 rgba(45, 106, 79, 0.03), inset 0 1px 0 rgba(255, 255, 255, 0.5);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.kpi-card:hover {
    transform: translateY(-1px);
    box-shadow: 0 6px 20px 0 rgba(45, 106, 79, 0.07);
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


</style>
""")

# ─── Load data ───────────────────────────────────────────────────────────────
df = load_data("data/shopnesia_clean1.csv")

# ─── SIDEBAR ─────────────────────────────────────────────────────────────────
with st.sidebar:

    if df is not None:
        # ── FILTER SECTION ────────────────────────────────────────────────────
        st.markdown('<p class="filter-heading"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" viewBox="0 0 16 16" style="vertical-align: middle; margin-right: 6px; display: inline-block; color: #2D6A4F;"><path d="M6 10.5a.5.5 0 0 1 .5-.5h3a.5.5 0 0 1 0 1h-3a.5.5 0 0 1-.5-.5zm-2-3a.5.5 0 0 1 .5-.5h7a.5.5 0 0 1 0 1h-7a.5.5 0 0 1-.5-.5zm-2-3a.5.5 0 0 1 .5-.5h11a.5.5 0 0 1 0 1h-11a.5.5 0 0 1-.5-.5z"/></svg> Filter Data</p>', unsafe_allow_html=True)

        available_years  = sorted(df["year"].unique().tolist())
        months_ordered   = ["Januari","Februari","Maret","April","Mei","Juni",
                            "Juli","Agustus","September","Oktober","November","Desember"]
        available_months = [m for m in months_ordered if m in df["month"].unique()]
        available_cats   = sorted(df["product_category"].unique().tolist())
        available_pays   = sorted(df["payment_method"].unique().tolist())

        available_cities = sorted(df["customer_city"].unique().tolist())

        # ── Tahun – pills ────────────────────────────────────────────────────
        st.markdown('<p class="filter-heading"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 16 16" style="vertical-align: middle; margin-right: 6px; display: inline-block; color: #2D6A4F;"><path d="M11 6.5a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1z"/><path d="M3.5 0a.5.5 0 0 1 .5-.5V1h8V.5a.5.5 0 0 1 1 0V1h1a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2V3a2 2 0 0 1 2-2h1V.5a.5.5 0 0 1 .5-.5zM1 4v10a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V4H1z"/></svg> Tahun</p>', unsafe_allow_html=True)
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
        st.markdown('<p class="filter-heading"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 16 16" style="vertical-align: middle; margin-right: 6px; display: inline-block; color: #2D6A4F;"><path d="M14 0H2a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V2a2 2 0 0 0-2-2zM1 3.857C1 3.384 1.448 3 2 3h12c.552 0 1 .384 1 .857v10.286c0 .473-.448.857-1 .857H2c-.552 0-1-.384-1-.857V3.857z"/><path d="M6.5 7a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm3 0a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm3 0a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm-9 3a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm3 0a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm3 0a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm3 0a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm-9 3a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm3 0a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm3 0a1 1 0 1 0 0-2 1 1 0 0 0 0 2z"/></svg> Bulan</p>', unsafe_allow_html=True)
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
        st.markdown('<p class="filter-heading"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 16 16" style="vertical-align: middle; margin-right: 6px; display: inline-block; color: #2D6A4F;"><path d="M4 2.5a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm3 0a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm3.5-.5a.5.5 0 0 0-.5.5v1a.5.5 0 0 0 .5.5h1a.5.5 0 0 0 .5-.5v-1a.5.5 0 0 0-.5-.5h-1zM4 5.5a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm3 0a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm3.5-.5a.5.5 0 0 0-.5.5v1a.5.5 0 0 0 .5.5h1a.5.5 0 0 0 .5-.5v-1a.5.5 0 0 0-.5-.5h-1zM4 8.5a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm3 0a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm3.5-.5a.5.5 0 0 0-.5.5v1a.5.5 0 0 0 .5.5h1a.5.5 0 0 0 .5-.5v-1a.5.5 0 0 0-.5-.5h-1zM4 11.5a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm3 0a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm3.5-.5a.5.5 0 0 0-.5.5v1a.5.5 0 0 0 .5.5h1a.5.5 0 0 0 .5-.5v-1a.5.5 0 0 0-.5-.5h-1z"/><path d="M2 1a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v14a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V1zm11 0H3v14h3v-2.5a.5.5 0 0 1 .5-.5h3a.5.5 0 0 1 .5.5V15h3V1z"/></svg> Kota</p>', unsafe_allow_html=True)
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
        st.markdown('<p class="filter-heading"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 16 16" style="vertical-align: middle; margin-right: 6px; display: inline-block; color: #2D6A4F;"><path d="M6 4.5a1.5 1.5 0 1 1-3 0 1.5 1.5 0 0 1 3 0zm-1 0a.5.5 0 1 0-1 0 .5.5 0 0 0 1 0z"/><path d="M2 1a1 1 0 0 0-1 1v4.586a1 1 0 0 0 .293.707l7 7a1 1 0 0 0 1.414 0l4.586-4.586a1 1 0 0 0 0-1.414l-7-7A1 1 0 0 0 6.586 1H2zm4 3.586-1.13 1.13c-.195.195-.512.195-.707 0L2.3 3.85c-.195-.195-.195-.512 0-.707L3.43 2.01c.195-.195.512-.195.707 0L5.3 3.15c.195.195.195.512 0 .707z"/></svg> Kategori</p>', unsafe_allow_html=True)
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
        st.markdown('<p class="filter-heading"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 16 16" style="vertical-align: middle; margin-right: 6px; display: inline-block; color: #2D6A4F;"><path d="M0 4a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2V4zm2-1a1 1 0 0 0-1 1v1h14V4a1 1 0 0 0-1-1H2zm13 4H1v5a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V7z"/><path d="M2 10a1 1 0 0 1 1-1h1a1 1 0 0 1 1 1v1a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1v-1z"/></svg> Payment</p>', unsafe_allow_html=True)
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
        st.markdown('<p class="filter-heading"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" viewBox="0 0 16 16" style="vertical-align: middle; margin-right: 6px; display: inline-block; color: #2D6A4F;"><path d="M11 2a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v12h.5a.5.5 0 0 1 0 1H.5a.5.5 0 0 1 0-1H1v-3a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v3h1V7a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v7h1V2zm1 12h2V2h-2v12zm-3 0V7H7v7h2zm-5 0v-3H2v3h2z"/></svg> Key Metrics</p>', unsafe_allow_html=True)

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
            kpi_svgs = {
                "payments": '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" fill="#2D6A4F" viewBox="0 0 16 16" style="flex-shrink:0;"><path d="M12.136.326A1.5 1.5 0 0 1 14 1.78V3h.5A1.5 1.5 0 0 1 16 4.5v9a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 0 13.5v-9a1.5 1.5 0 0 1 1.432-1.499L12.136.326zM5.562 3H13V1.78a.5.5 0 0 0-.621-.484L5.562 3zM1.5 4a.5.5 0 0 0-.5.5v9a.5.5 0 0 0 .5.5h13a.5.5 0 0 0 .5-.5v-9a.5.5 0 0 0-.5-.5h-13z"/></svg>',
                "shopping_cart": '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" fill="#2D6A4F" viewBox="0 0 16 16" style="flex-shrink:0;"><path d="M0 1.5A.5.5 0 0 1 .5 1H2a.5.5 0 0 1 .485.379L2.89 3H14.5a.5.5 0 0 1 .49.598l-1 5a.5.5 0 0 1-.465.401H4.89l-.26 1.341a.25.25 0 0 0 .248.279h9.8a.5.5 0 0 1 0 1h-9.8a1.25 1.25 0 0 1-1.227-1.501L5.25 9.57l-.396-2.043L3.89 3H.5a.5.5 0 0 1-.5-.5zM11.5 11a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3zm-6 0a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3z"/></svg>',
                "inventory_2": '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" fill="#2D6A4F" viewBox="0 0 16 16" style="flex-shrink:0;"><path d="M8.186 1.113a.5.5 0 0 0-.372 0L1.846 3.5l2.404.961L10.404 2l-2.218-.887zm3.564 1.426L5.596 5 8 5.961 14.154 3.5l-2.404-.961zm3.25 1.7-6.5 2.6v7.922l6.5-2.6V4.24zM7.5 14.762V6.838L1 4.24v7.922l6.5 2.6zM1.494 3.155A.5.5 0 0 1 2 3h12a.5.5 0 0 1 .494.314l.006.013-6.5 2.6-6.5-2.6.006-.013z"/></svg>',
                "star": '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" fill="#2D6A4F" viewBox="0 0 16 16" style="flex-shrink:0;"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.83-4.73L.173 6.765c-.329-.314-.158-.888.283-.95l4.898-.696L7.538.792c.197-.39.73-.39.927 0l2.184 4.327 4.898.696c.441.062.612.636.282.95l-3.522 3.356.83 4.73c.078.443-.36.79-.746.592L8 13.187l-4.389 2.256z"/></svg>',
                "assignment_return": '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" fill="#2D6A4F" viewBox="0 0 16 16" style="flex-shrink:0;"><path fill-rule="evenodd" d="M8 3a5 5 0 1 1-4.546 2.914.5.5 0 0 0-.908-.417A6 6 0 1 0 8 2v1z"/><path d="M8 4.466V.534a.25.25 0 0 0-.41-.192L5.23 2.308a.25.25 0 0 0 0 .384l2.36 1.966A.25.25 0 0 0 8 4.466z"/></svg>',
                "local_shipping": '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" fill="#2D6A4F" viewBox="0 0 16 16" style="flex-shrink:0;"><path d="M0 3.5A1.5 1.5 0 0 1 1.5 2h9A1.5 1.5 0 0 1 12 3.5V5h1.02a1.5 1.5 0 0 1 1.17.563l1.481 1.85a1.5 1.5 0 0 1 .329.938V10.5a1.5 1.5 0 0 1-1.5 1.5H14a2 2 0 1 1-4 0H5a2 2 0 1 1-3.998-.085A1.5 1.5 0 0 1 0 10.5v-7zm1.294 7.456A1.999 1.999 0 0 1 4.732 11h5.536a2.01 2.01 0 0 1 .732-.732V3.5a.5.5 0 0 0-.5-.5h-9a.5.5 0 0 0-.5.5v7a.5.5 0 0 0 .294.456zM12 10a2 2 0 0 1 1.732-1H12v1zm2.394-3a.5.5 0 0 0-.39-.192H12v1.5h2.394V7zM5 12a1 1 0 1 0 0 2 1 1 0 0 0 0-2zm7 0a1 1 0 1 0 0 2 1 1 0 0 0 0-2z"/></svg>'
            }
            for icon, label, value in kpis:
                svg_img = kpi_svgs.get(icon, '')
                st.markdown(f"""
                <div class="kpi-card">
                    <div class="kpi-icon" style="display:flex; align-items:center; justify-content:center;">{svg_img}</div>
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
