def generate_business_insights(df):
    """
    Analyzes dataframe to output list of recommendations and insights.
    """
    insights = []
    
    # 1. Total revenue check
    if 'revenue' in df.columns:
        total_rev = df['revenue'].sum()
        insights.append(f"Total Pendapatan Terkumpul: Rp {total_rev:,.2f}")
        
    # 2. Top category check
    if 'category' in df.columns and 'revenue' in df.columns:
        top_cat = df.groupby('category')['revenue'].sum().idxmax()
        insights.append(f"Kategori dengan Kontribusi Terbesar: **{top_cat}**.")
        
    # 3. Operations check (delivery status)
    if 'status' in df.columns:
        delivered_pct = (df['status'] == 'Delivered').mean() * 100
        insights.append(f"Persentase Pengiriman Sukses (Delivered): **{delivered_pct:.1f}%**.")
        
    return insights
