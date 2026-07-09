import streamlit as st

# ─── Single page_config call (Must be at the very top of app.py) ──────────────
st.set_page_config(
    page_title="Shopnesia Business Dashboard",
    page_icon="🛍️",
    layout="wide",
)

# ─── Define pages ─────────────────────────────────────────────────────────────
dashboard_page  = st.Page("pages/Dashboard.py",   title="Dashboard",   icon=":material/dashboard:")
sales_page      = st.Page("pages/Sales_Performance.py", title="Sales Performance", icon=":material/trending_up:")
product_page    = st.Page("pages/Product_Performance.py", title="Product Performance", icon=":material/shopping_bag:")
customer_page   = st.Page("pages/Customer_Analysis.py", title="Customer Analysis", icon=":material/group:")
operations_page = st.Page("pages/Operations.py", title="Operations", icon=":material/settings:")
insight_page    = st.Page("pages/Business_Insight.py", title="Business Insight", icon=":material/lightbulb:")

pages = [dashboard_page, sales_page, product_page, customer_page, operations_page, insight_page]

# ─── Sidebar Header (Custom logo text at the top left) ──────────────────────────
with st.sidebar:
    st.html("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');
    
    html, body, [class*="css"] { font-family: 'Outfit', sans-serif; }

    .sidebar-brand-container {
        padding: 0.8rem 0.5rem 0.2rem 0.5rem;
        margin-bottom: 0.2rem;
    }
    .sidebar-brand-title {
        font-size: 1.8rem;
        font-weight: 800;
        color: #2D6A4F;
        letter-spacing: 1px;
        line-height: 1.2;
    }
    .sidebar-brand-subtitle {
        font-size: 0.65rem;
        color: #6B7280;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin-top: -0.1rem;
    }
    </style>
    <div class="sidebar-brand-container">
        <div class="sidebar-brand-title">Shopnesia</div>
        <div class="sidebar-brand-subtitle">Business Intelligence</div>
    </div>
    <hr class="sb-divider" style="margin-top: 0.4rem; margin-bottom: 1rem; border: none; border-top: 1px solid #E5E7EB;">
    """)

    for page in pages:
        st.page_link(page, icon=page.icon)
    
    st.html('<hr class="sb-divider" style="margin-top: 1rem; margin-bottom: 0.5rem; border: none; border-top: 1px solid #E5E7EB;">')

# ─── Navigation (Hidden default sidebar menu) ─────────────────────────────────
pg = st.navigation(
    pages,
    position="hidden",
)

pg.run()
