import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# ── Elegant Green Palette (Donezo-inspired) ──────────────────────────────────
COLOR_PRIMARY  = "#40916C"   # Medium forest green  — main bars / lines
COLOR_DARK     = "#1B4332"   # Deep forest green    — featured / accent
COLOR_TEAL     = "#2D9596"   # Teal                 — secondary series
COLOR_SECONDARY = "#E63946"  # Warm red             — returns / negatives
COLOR_WARNING  = "#F4A261"   # Warm amber           — warnings
COLOR_MUTED    = "#74C69D"   # Mint green           — muted elements
COLOR_SAGE     = "#52B788"   # Sage green           — highlights
COLOR_INDIGO   = "#6366F1"   # Indigo               — complementary accent

# Varied elegant multi-category palette (forest → mint → teal → indigo)
COLOR_PALETTE = ["#1B4332", "#40916C", "#52B788", "#2D9596", "#74C69D", "#6366F1", "#95D5B2"]

# Uniform chart height — sized to fit all pages in 826px viewport without scroll
CHART_HEIGHT = 270


def create_revenue_trend_chart(df):
    """
    Creates a line chart for monthly revenue trend from 2021 to 2023. (KPI: Revenue)
    """
    trend_df = df.copy()
    trend_df['Year-Month'] = trend_df['order_date'].dt.strftime('%Y-%m')
    monthly_trend = trend_df.groupby('Year-Month')['revenue'].sum().reset_index()
    monthly_trend.columns = ['Bulan-Tahun', 'Revenue (IDR)']
    
    fig = px.line(
        monthly_trend,
        x='Bulan-Tahun',
        y='Revenue (IDR)',
        title='Revenue Trend (2021-2023)',
        markers=True,
        template='plotly_white',
        color_discrete_sequence=[COLOR_DARK]
    )
    
    # Get the actual max month in data so we don't hardcode
    x_min = monthly_trend['Bulan-Tahun'].min()
    x_max = monthly_trend['Bulan-Tahun'].max()

    fig.update_layout(
        height=CHART_HEIGHT,
        xaxis_title="",
        yaxis_title="Pendapatan (Rp)",
        hovermode="x unified",
        margin=dict(l=40, r=20, t=40, b=20),
        title_font=dict(size=13, family="Outfit, Inter, sans-serif", weight="bold"),
        yaxis=dict(tickformat=",.0f"),
        xaxis=dict(range=[x_min, x_max])
    )
    return fig

def create_orders_by_category_chart(df):
    """
    Creates a donut/pie chart for Order count by category. (KPI: Orders)
    """
    cat_df = df.groupby('product_category')['order_id'].nunique().reset_index()
    cat_df.columns = ['Kategori', 'Total Orders']
    
    fig = px.pie(
        cat_df,
        values='Total Orders',
        names='Kategori',
        title='Orders by Category',
        hole=0.4,
        color_discrete_sequence=COLOR_PALETTE,
        template='plotly_white'
    )
    
    fig.update_traces(textposition='inside', textinfo='percent')
    fig.update_layout(
        height=CHART_HEIGHT,
        showlegend=True,
        legend=dict(
            orientation="v", 
            yanchor="middle", 
            y=0.5, 
            xanchor="left", 
            x=1.0,
            font=dict(size=9)
        ),
        margin=dict(l=10, r=80, t=40, b=10),
        title_font=dict(size=13, family="Outfit, Inter, sans-serif", weight="bold")
    )
    return fig

def create_return_rate_by_category_chart(df):
    """
    Creates a horizontal bar chart for return rate by category. (KPI: Return)
    """
    ret_df = df.groupby('product_category')['is_returned'].mean().reset_index()
    ret_df['Return Rate (%)'] = ret_df['is_returned'] * 100
    ret_df = ret_df.sort_values(by='Return Rate (%)', ascending=True)
    
    fig = px.bar(
        ret_df,
        y='product_category',
        x='Return Rate (%)',
        orientation='h',
        title='Return Rate by Category (%)',
        template='plotly_white',
        color_discrete_sequence=[COLOR_SECONDARY]  # red for returns
    )
    
    fig.update_layout(
        height=CHART_HEIGHT,
        xaxis_title="Return Rate (%)",
        yaxis_title="",
        coloraxis_showscale=False,
        margin=dict(l=80, r=20, t=40, b=20),
        title_font=dict(size=13, family="Outfit, Inter, sans-serif", weight="bold")
    )
    return fig

def create_delivery_time_by_city_chart(df):
    """
    Creates a bar chart showing average delivery days by city. (KPI: Delivery)
    """
    del_df = df.groupby('customer_city')['delivery_days'].mean().reset_index()
    del_df.columns = ['City', 'Avg Delivery (Days)']
    del_df = del_df.sort_values('Avg Delivery (Days)', ascending=False)
    
    fig = px.bar(
        del_df,
        x='City',
        y='Avg Delivery (Days)',
        title='Avg Delivery Duration by City',
        template='plotly_white',
        color_discrete_sequence=[COLOR_TEAL]
    )
    
    fig.update_layout(
        height=CHART_HEIGHT,
        xaxis_title="",
        yaxis_title="Hari",
        coloraxis_showscale=False,
        margin=dict(l=40, r=20, t=40, b=60), # increase bottom margin for rotated labels
        title_font=dict(size=13, family="Outfit, Inter, sans-serif", weight="bold"),
        xaxis=dict(tickangle=-45, tickmode='linear')
    )
    return fig

def create_rating_distribution_chart(df):
    """
    Creates a bar chart of the Rating Distribution. (KPI: Rating)
    """
    rating_counts = df['rating'].value_counts().reset_index()
    rating_counts.columns = ['Rating', 'Jumlah Order']
    rating_counts = rating_counts.sort_values('Rating')
    rating_counts['Rating'] = rating_counts['Rating'].astype(str) + " ⭐"
    
    fig = px.bar(
        rating_counts,
        x='Rating',
        y='Jumlah Order',
        title='Rating Distribution',
        template='plotly_white',
        color_discrete_sequence=[COLOR_INDIGO]
    )
    
    fig.update_layout(
        height=CHART_HEIGHT,
        xaxis_title="",
        yaxis_title="Jumlah Order",
        coloraxis_showscale=False,
        margin=dict(l=40, r=20, t=40, b=20),
        title_font=dict(size=13, family="Outfit, Inter, sans-serif", weight="bold")
    )
    return fig

def create_revenue_per_year_chart(df):
    """
    Creates a bar chart comparing revenue by year.
    """
    year_df = df.groupby('year')['revenue'].sum().reset_index()
    year_df.columns = ['Year', 'Revenue (IDR)']
    year_df['Year'] = year_df['Year'].astype(str)
    
    fig = px.bar(
        year_df,
        x='Year',
        y='Revenue (IDR)',
        title='Revenue per Year',
        template='plotly_white',
        color='Year', color_discrete_sequence=["#1B4332", "#40916C", "#74C69D"]
    )
    fig.update_layout(
        height=CHART_HEIGHT,
        xaxis_title="",
        yaxis_title="Revenue (Rp)",
        coloraxis_showscale=False,
        margin=dict(l=40, r=20, t=40, b=20),
        title_font=dict(size=13, family="Outfit, Inter, sans-serif", weight="bold")
    )
    return fig

def create_revenue_per_category_chart(df):
    """
    Creates a horizontal bar chart of revenue by category.
    """
    cat_df = df.groupby('product_category')['revenue'].sum().reset_index()
    cat_df.columns = ['Category', 'Revenue (IDR)']
    cat_df = cat_df.sort_values(by='Revenue (IDR)', ascending=True)
    
    fig = px.bar(
        cat_df,
        y='Category',
        x='Revenue (IDR)',
        orientation='h',
        title='Revenue per Category',
        template='plotly_white',
        color_discrete_sequence=[COLOR_SAGE]
    )
    fig.update_layout(
        height=CHART_HEIGHT,
        xaxis_title="Revenue (Rp)",
        yaxis_title="",
        coloraxis_showscale=False,
        margin=dict(l=80, r=20, t=40, b=20),
        title_font=dict(size=13, family="Outfit, Inter, sans-serif", weight="bold")
    )
    return fig

def create_revenue_contribution_chart(df):
    """
    Creates a donut chart of revenue contribution by category.
    """
    cat_df = df.groupby('product_category')['revenue'].sum().reset_index()
    cat_df.columns = ['Category', 'Revenue (IDR)']
    
    fig = px.pie(
        cat_df,
        values='Revenue (IDR)',
        names='Category',
        title='Revenue Contribution (%)',
        hole=0.4,
        color_discrete_sequence=COLOR_PALETTE,
        template='plotly_white'
    )
    fig.update_traces(textposition='inside', textinfo='percent')
    fig.update_layout(
        height=CHART_HEIGHT,
        showlegend=True,
        legend=dict(
            orientation="v", 
            yanchor="middle", 
            y=0.5, 
            xanchor="left", 
            x=1.0,
            font=dict(size=9)
        ),
        margin=dict(l=10, r=80, t=40, b=10),
        title_font=dict(size=13, family="Outfit, Inter, sans-serif", weight="bold")
    )
    return fig

def create_price_distribution_chart(df):
    """
    Creates a histogram showing the distribution of product prices (final_price).
    """
    fig = px.histogram(
        df,
        x='final_price',
        nbins=30,
        title='Price Distribution',
        template='plotly_white',
        color_discrete_sequence=[COLOR_TEAL]
    )
    fig.update_layout(
        height=CHART_HEIGHT,
        xaxis_title="Harga Akhir (Rp)",
        yaxis_title="Jumlah Transaksi",
        margin=dict(l=40, r=20, t=40, b=20),
        title_font=dict(size=13, family="Outfit, Inter, sans-serif", weight="bold")
    )
    return fig

def create_quantity_sold_by_category_chart(df):
    """
    Creates a vertical bar chart of the total quantity sold per category.
    """
    qty_df = df.groupby('product_category')['quantity'].sum().reset_index()
    qty_df.columns = ['Category', 'Quantity Sold']
    qty_df = qty_df.sort_values(by='Quantity Sold', ascending=False)
    
    fig = px.bar(
        qty_df,
        x='Category',
        y='Quantity Sold',
        title='Quantity Sold by Category',
        template='plotly_white',
        color_discrete_sequence=[COLOR_DARK]
    )
    fig.update_layout(
        height=CHART_HEIGHT,
        xaxis_title="",
        yaxis_title="Total Qty Sold",
        margin=dict(l=40, r=20, t=40, b=20),
        title_font=dict(size=13, family="Outfit, Inter, sans-serif", weight="bold")
    )
    return fig

def create_customer_age_distribution_chart(df):
    """
    Creates a histogram showing the distribution of customer age.
    """
    fig = px.histogram(
        df,
        x='customer_age',
        nbins=20,
        title='Customer Age Distribution',
        template='plotly_white',
        color_discrete_sequence=[COLOR_INDIGO]
    )
    fig.update_layout(
        height=CHART_HEIGHT,
        xaxis_title="Umur Pelanggan",
        yaxis_title="Jumlah Transaksi",
        margin=dict(l=40, r=20, t=40, b=20),
        title_font=dict(size=13, family="Outfit, Inter, sans-serif", weight="bold")
    )
    return fig

def create_revenue_by_age_chart(df):
    """
    Creates a bar chart of total revenue by binned age groups.
    """
    age_df = df.copy()
    bins = [0, 20, 30, 40, 50, 60, 100]
    labels = ['<20', '20-29', '30-39', '40-49', '50-59', '60+']
    age_df['Age Group'] = pd.cut(age_df['customer_age'], bins=bins, labels=labels)
    
    rev_age = age_df.groupby('Age Group', observed=True)['revenue'].sum().reset_index()
    
    fig = px.bar(
        rev_age,
        x='Age Group',
        y='revenue',
        title='Revenue by Age Group',
        template='plotly_white',
        color_discrete_sequence=[COLOR_WARNING]
    )
    fig.update_layout(
        height=CHART_HEIGHT,
        xaxis_title="Kelompok Umur",
        yaxis_title="Revenue (Rp)",
        margin=dict(l=40, r=20, t=40, b=20),
        title_font=dict(size=13, family="Outfit, Inter, sans-serif", weight="bold")
    )
    return fig

def create_rating_by_age_chart(df):
    """
    Creates a bar chart of average rating by binned age groups.
    """
    age_df = df.copy()
    bins = [0, 20, 30, 40, 50, 60, 100]
    labels = ['<20', '20-29', '30-39', '40-49', '50-59', '60+']
    age_df['Age Group'] = pd.cut(age_df['customer_age'], bins=bins, labels=labels)
    
    rate_age = age_df.groupby('Age Group', observed=True)['rating'].mean().reset_index()
    
    fig = px.bar(
        rate_age,
        x='Age Group',
        y='rating',
        title='Average Rating by Age Group',
        template='plotly_white',
        color_discrete_sequence=[COLOR_SAGE]
    )
    fig.update_layout(
        height=CHART_HEIGHT,
        xaxis_title="Kelompok Umur",
        yaxis_title="Rata-rata Rating",
        margin=dict(l=40, r=20, t=40, b=20),
        title_font=dict(size=13, family="Outfit, Inter, sans-serif", weight="bold")
    )
    return fig

def create_revenue_by_payment_chart(df):
    """
    Creates a horizontal bar chart of revenue by payment method.
    """
    pay_df = df.groupby('payment_method')['revenue'].sum().reset_index()
    pay_df.columns = ['Payment Method', 'Revenue (IDR)']
    pay_df = pay_df.sort_values(by='Revenue (IDR)', ascending=True)
    
    fig = px.bar(
        pay_df,
        y='Payment Method',
        x='Revenue (IDR)',
        orientation='h',
        title='Revenue by Payment Method',
        template='plotly_white',
        color_discrete_sequence=[COLOR_DARK]
    )
    fig.update_layout(
        height=CHART_HEIGHT,
        xaxis_title="Revenue (Rp)",
        yaxis_title="",
        margin=dict(l=100, r=20, t=40, b=20),
        title_font=dict(size=13, family="Outfit, Inter, sans-serif", weight="bold")
    )
    return fig

def create_return_reason_chart(df):
    """
    Creates a bar chart showing return reason frequency.
    """
    ret_reason = df[df['is_returned'] == True]['return_reason'].value_counts().reset_index()
    ret_reason.columns = ['Reason', 'Count']
    
    fig = px.bar(
        ret_reason,
        x='Reason',
        y='Count',
        title='Return Reason Analysis',
        template='plotly_white',
        color_discrete_sequence=[COLOR_SECONDARY]
    )
    fig.update_layout(
        height=CHART_HEIGHT,
        xaxis_title="",
        yaxis_title="Total Returns",
        margin=dict(l=40, r=20, t=40, b=20),
        title_font=dict(size=13, family="Outfit, Inter, sans-serif", weight="bold")
    )
    return fig

def create_delivery_days_distribution_chart(df):
    """
    Creates a histogram/bar chart of delivery days.
    """
    del_counts = df['delivery_days'].value_counts().reset_index()
    del_counts.columns = ['Delivery Days', 'Orders']
    del_counts = del_counts.sort_values('Delivery Days')
    del_counts['Delivery Days'] = del_counts['Delivery Days'].astype(int).astype(str) + " Hari"
    
    fig = px.bar(
        del_counts,
        x='Delivery Days',
        y='Orders',
        title='Delivery Days Distribution',
        template='plotly_white',
        color_discrete_sequence=[COLOR_TEAL]
    )
    fig.update_layout(
        height=CHART_HEIGHT,
        xaxis_title="",
        yaxis_title="Orders",
        margin=dict(l=40, r=20, t=40, b=20),
        title_font=dict(size=13, family="Outfit, Inter, sans-serif", weight="bold")
    )
    return fig
