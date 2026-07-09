import pandas as pd

def apply_filters(df, selected_years=None, selected_months=None, selected_categories=None, selected_payments=None, selected_cities=None):
    """
    Applies filters to the Shopnesia dataframe based on Year, Month, Category, Payment Method, and City.
    """
    filtered_df = df.copy()
    
    if selected_years:
        filtered_df = filtered_df[filtered_df['year'].isin(selected_years)]
        
    if selected_months:
        filtered_df = filtered_df[filtered_df['month'].isin(selected_months)]
        
    if selected_categories:
        filtered_df = filtered_df[filtered_df['product_category'].isin(selected_categories)]
        
    if selected_payments:
        filtered_df = filtered_df[filtered_df['payment_method'].isin(selected_payments)]
        
    if selected_cities:
        filtered_df = filtered_df[filtered_df['customer_city'].isin(selected_cities)]
        
    return filtered_df
