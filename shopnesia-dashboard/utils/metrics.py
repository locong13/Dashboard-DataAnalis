import pandas as pd

def format_revenue(value):
    """
    Formats revenue into Rp X.X M (Billions) or Rp X.X Jt (Millions)
    """
    if value >= 1_000_000_000:
        return f"Rp {value / 1_000_000_000:.1f} M"
    elif value >= 1_000_000:
        return f"Rp {value / 1_000_000:.1f} Jt"
    else:
        return f"Rp {value:,.0f}"

def calculate_dashboard_metrics(df):
    """
    Calculates key metrics for the Shopnesia Business Dashboard based on the current filtered dataframe.
    """
    if df is None or len(df) == 0:
        return {
            'revenue_raw': 0,
            'revenue': "Rp 0",
            'orders': "0",
            'quantity': "0",
            'rating': "0.00 ⭐",
            'return_rate': "0.0 %",
            'delivery_time': "0.0 Hari"
        }
        
    revenue_raw = df['revenue'].sum() if 'revenue' in df.columns else 0
    revenue = format_revenue(revenue_raw)
    
    orders_raw = df['order_id'].nunique() if 'order_id' in df.columns else 0
    orders = f"{orders_raw:,}"
    
    qty_raw = df['quantity'].sum() if 'quantity' in df.columns else 0
    quantity = f"{qty_raw:,}"
    
    rating_raw = df['rating'].mean() if 'rating' in df.columns else 0
    rating = f"{rating_raw:.2f} ⭐"
    
    ret_raw = df['is_returned'].mean() * 100 if 'is_returned' in df.columns else 0
    return_rate = f"{ret_raw:.1f} %"
    
    del_raw = df['delivery_days'].mean() if 'delivery_days' in df.columns else 0
    delivery_time = f"{del_raw:.1f} Hari"
    
    return {
        'revenue_raw': revenue_raw,
        'revenue': revenue,
        'orders': orders,
        'quantity': quantity,
        'rating': rating,
        'return_rate': return_rate,
        'delivery_time': delivery_time
    }
