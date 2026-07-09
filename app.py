import streamlit as st

# ─── Single page_config call (Must be at the very top of app.py) ──────────────
st.set_page_config(
    page_title="Shopnesia Business Dashboard",
    page_icon="🛍️",
    layout="wide",
)

# ─── Define pages ─────────────────────────────────────────────────────────────
dashboard_page  = st.Page("pages/Dashboard.py",   title="Dashboard",   icon="📊")
sales_page      = st.Page("pages/Sales_Performance.py", title="Sales Performance", icon="💰")
product_page    = st.Page("pages/Product_Performance.py", title="Product Performance", icon="📦")
customer_page   = st.Page("pages/Customer_Analysis.py", title="Customer Analysis", icon="👥")
operations_page = st.Page("pages/Operations.py", title="Operations", icon="⚙️")
insight_page    = st.Page("pages/Business_Insight.py", title="Business Insight", icon="💡")

# ─── Navigation (Flat list) ──────────────────────────────────────────────────
pg = st.navigation(
    [dashboard_page, sales_page, product_page, customer_page, operations_page, insight_page],
    position="sidebar",
    expanded=True
)

pg.run()
