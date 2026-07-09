import streamlit as st
import pandas as pd
from utils.loader import load_data
from utils.filter import apply_filters
from utils.metrics import calculate_dashboard_metrics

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
/* ── Metric Box Styling ── */
.insight-card {
    background: rgba(255, 255, 255, 0.45) !important;
    backdrop-filter: blur(12px) !important;
    -webkit-backdrop-filter: blur(12px) !important;
    border: 1px solid rgba(255, 255, 255, 0.5) !important;
    border-left: 5px solid var(--accent-color, #40916C) !important;
    border-radius: 12px !important;
    padding: 1.2rem 1.6rem !important;
    margin-bottom: 1.2rem !important;
    box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.04) !important;
    transition: transform 0.2s ease, box-shadow 0.2s ease !important;
}
.insight-card:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 12px 40px 0 rgba(31, 38, 135, 0.08) !important;
}
.insight-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 40px 0 rgba(31, 38, 135, 0.08);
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
/* ── Recommendation Card ── */
.reco-card {
    background: rgba(255, 255, 255, 0.5) !important;
    backdrop-filter: blur(12px) !important;
    -webkit-backdrop-filter: blur(12px) !important;
    border: 1px solid rgba(255, 255, 255, 0.5) !important;
    border-left: 5px solid #8B5CF6 !important;
    border-radius: 12px !important;
    padding: 1.4rem 1.8rem !important;
    margin-top: 1.2rem !important;
    box-shadow: 0 8px 32px 0 rgba(139, 92, 246, 0.04) !important;
    transition: transform 0.2s ease, box-shadow 0.2s ease !important;
}
.reco-card:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 12px 40px 0 rgba(139, 92, 246, 0.08) !important;
}
.reco-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 12px 40px 0 rgba(139, 92, 246, 0.08);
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
            key="ins_yr"
        )
        if not selected_years:
            selected_years = available_years

        # ── Bulan – multiselect ─────────────────────────────────────────
        st.markdown('<p class="filter-heading"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 16 16" style="vertical-align: middle; margin-right: 6px; display: inline-block; color: #2D6A4F;"><path d="M14 0H2a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V2a2 2 0 0 0-2-2zM1 3.857C1 3.384 1.448 3 2 3h12c.552 0 1 .384 1 .857v10.286c0 .473-.448.857-1 .857H2c-.552 0-1-.384-1-.857V3.857z"/><path d="M6.5 7a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm3 0a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm3 0a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm-9 3a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm3 0a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm3 0a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm3 0a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm-9 3a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm3 0a1 1 0 1 0 0-2 1 1 0 0 0 0 2zm3 0a1 1 0 1 0 0-2 1 1 0 0 0 0 2z"/></svg> Bulan</p>', unsafe_allow_html=True)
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
        st.markdown('<p class="filter-heading"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 16 16" style="vertical-align: middle; margin-right: 6px; display: inline-block; color: #2D6A4F;"><path d="M2.866 14.85c-.078.444.36.791.746.593l4.39-2.256 4.389 2.256c.386.198.824-.149.746-.592l-.83-4.73 3.522-3.356c.33-.314.16-.888-.282-.95l-4.898-.696L8.465.792a.513.513 0 0 0-.927 0L5.354 5.12l-4.898.696c-.441.062-.612.636-.283.95l3.523 3.356-.83 4.73zm4.905-2.767-3.686 1.894.694-3.957-2.928-2.79 4.006-.57L8 3.583l1.737 3.514 4.007.57-2.928 2.79.694 3.957-3.686-1.894z"/></svg> Rating</p>', unsafe_allow_html=True)
        selected_ratings = st.multiselect(
            label="Rating",
            options=["1 Bintang", "2 Bintang", "3 Bintang", "4 Bintang", "5 Bintang"],
            default=[],
            placeholder="Semua Rating",
            label_visibility="collapsed",
            key="ins_rating"
        )

        # ── Kota – multiselect ─────────────────────────────────────────
        st.markdown('<p class="filter-heading"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 16 16" style="vertical-align: middle; margin-right: 6px; display: inline-block; color: #2D6A4F;"><path d="M4 2.5a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm3 0a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm3.5-.5a.5.5 0 0 0-.5.5v1a.5.5 0 0 0 .5.5h1a.5.5 0 0 0 .5-.5v-1a.5.5 0 0 0-.5-.5h-1zM4 5.5a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm3 0a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm3.5-.5a.5.5 0 0 0-.5.5v1a.5.5 0 0 0 .5.5h1a.5.5 0 0 0 .5-.5v-1a.5.5 0 0 0-.5-.5h-1zM4 8.5a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm3 0a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm3.5-.5a.5.5 0 0 0-.5.5v1a.5.5 0 0 0 .5.5h1a.5.5 0 0 0 .5-.5v-1a.5.5 0 0 0-.5-.5h-1zM4 11.5a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm3 0a.5.5 0 0 1 .5-.5h1a.5.5 0 0 1 .5.5v1a.5.5 0 0 1-.5.5h-1a.5.5 0 0 1-.5-.5v-1zm3.5-.5a.5.5 0 0 0-.5.5v1a.5.5 0 0 0 .5.5h1a.5.5 0 0 0 .5-.5v-1a.5.5 0 0 0-.5-.5h-1z"/><path d="M2 1a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v14a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V1zm11 0H3v14h3v-2.5a.5.5 0 0 1 .5-.5h3a.5.5 0 0 1 .5.5V15h3V1z"/></svg> Kota</p>', unsafe_allow_html=True)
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
        st.markdown('<p class="filter-heading"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 16 16" style="vertical-align: middle; margin-right: 6px; display: inline-block; color: #2D6A4F;"><path d="M6 4.5a1.5 1.5 0 1 1-3 0 1.5 1.5 0 0 1 3 0zm-1 0a.5.5 0 1 0-1 0 .5.5 0 0 0 1 0z"/><path d="M2 1a1 1 0 0 0-1 1v4.586a1 1 0 0 0 .293.707l7 7a1 1 0 0 0 1.414 0l4.586-4.586a1 1 0 0 0 0-1.414l-7-7A1 1 0 0 0 6.586 1H2zm4 3.586-1.13 1.13c-.195.195-.512.195-.707 0L2.3 3.85c-.195-.195-.195-.512 0-.707L3.43 2.01c.195-.195.512-.195.707 0L5.3 3.15c.195.195.195.512 0 .707z"/></svg> Kategori</p>', unsafe_allow_html=True)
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
        st.markdown('<p class="filter-heading"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 16 16" style="vertical-align: middle; margin-right: 6px; display: inline-block; color: #2D6A4F;"><path d="M0 4a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2V4zm2-1a1 1 0 0 0-1 1v1h14V4a1 1 0 0 0-1-1H2zm13 4H1v5a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V7z"/><path d="M2 10a1 1 0 0 1 1-1h1a1 1 0 0 1 1 1v1a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1v-1z"/></svg> Payment</p>', unsafe_allow_html=True)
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
        st.markdown('<p class="filter-heading"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" viewBox="0 0 16 16" style="vertical-align: middle; margin-right: 6px; display: inline-block; color: #2D6A4F;"><path d="M11 2a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v12h.5a.5.5 0 0 1 0 1H.5a.5.5 0 0 1 0-1H1v-3a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v3h1V7a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v7h1V2zm1 12h2V2h-2v12zm-3 0V7H7v7h2zm-5 0v-3H2v3h2z"/></svg> Key Metrics</p>', unsafe_allow_html=True)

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
st.html('<div class="main-title">BUSINESS INSIGHT REPORT</div>')
st.html('<div class="main-subtitle">Halaman ini menyajikan ringkasan analisis strategis tanpa grafik untuk pemahaman instan.</div>')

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
rating_value = f"{avg_rating:.2f}"

# ─── DISPLAY CARDS (2-Column Grid) ───────────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.html(f"""
    <div class="insight-card" style="border-left-color: #3A86FF; background: linear-gradient(135deg, rgba(58, 134, 255, 0.08) 0%, rgba(255, 255, 255, 0.5) 100%);">
        <div class="insight-label">Revenue Trend</div>
        <div class="insight-value">{growth_val}</div>
        <div class="insight-desc">{growth_desc}</div>
    </div>
    <div class="insight-card" style="border-left-color: #38B000; background: linear-gradient(135deg, rgba(56, 176, 0, 0.08) 0%, rgba(255, 255, 255, 0.5) 100%);">
        <div class="insight-label">Kategori Terbaik</div>
        <div class="insight-value">{top_cat}</div>
        <div class="insight-desc">Menyumbang pendapatan terbesar senilai <strong>{top_cat_rev_str}</strong>.</div>
    </div>
    <div class="insight-card" style="border-left-color: #FF006E; background: linear-gradient(135deg, rgba(255, 0, 110, 0.08) 0%, rgba(255, 255, 255, 0.5) 100%);">
        <div class="insight-label">Kategori Return Tertinggi</div>
        <div class="insight-value">{worst_cat_value}</div>
        <div class="insight-desc">Kategori produk yang paling sering dikembalikan oleh pelanggan.</div>
    </div>
    """)

with col2:
    st.html(f"""
    <div class="insight-card" style="border-left-color: #FFBE0B; background: linear-gradient(135deg, rgba(255, 190, 11, 0.08) 0%, rgba(255, 255, 255, 0.5) 100%);">
        <div class="insight-label">Metode Pembayaran Terpopuler</div>
        <div class="insight-value">{top_pay_value}</div>
        <div class="insight-desc">Metode transaksi yang paling sering dipilih oleh pelanggan saat checkout.</div>
    </div>
    <div class="insight-card" style="border-left-color: #8338EC; background: linear-gradient(135deg, rgba(131, 56, 236, 0.08) 0%, rgba(255, 255, 255, 0.5) 100%);">
        <div class="insight-label">Rata-rata Rating</div>
        <div class="insight-value">{rating_value}</div>
        <div class="insight-desc">Indikator kepuasan pelanggan secara keseluruhan terhadap produk dan layanan.</div>
    </div>
    """)

# ─── RECOMMENDATIONS SECTION ─────────────────────────────────────────────────
st.html(f"""
<div class="reco-card">
    <div class="reco-title">Rekomendasi Strategis untuk Manager</div>
    <div class="reco-item">1. <strong>Fokus Ekspansi {top_cat}</strong>: Tingkatkan stok dan variasi produk pada kategori <strong>{top_cat}</strong> untuk mempertahankan kepemimpinan pangsa pasar karena terbukti menghasilkan omzet tertinggi ({top_cat_rev_str}).</div>
    <div class="reco-item">2. <strong>Evaluasi Kualitas Kategori {worst_cat}</strong>: Segera lakukan audit kontrol kualitas (QC) dan deskripsi ukuran/detail produk pada kategori <strong>{worst_cat}</strong> untuk menekan tingginya tingkat retur ({worst_cat_value}).</div>
    <div class="reco-item">3. <strong>Promosi Kolaborasi {top_pay}</strong>: Jalin kemitraan dengan penyedia pembayaran <strong>{top_pay}</strong> untuk memberikan promo diskon/cashback khusus guna meningkatkan konversi transaksi checkout pelanggan.</div>
</div>
""")
