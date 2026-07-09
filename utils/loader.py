import pandas as pd
import streamlit as st
import os

@st.cache_data
def load_data(file_path):
    """
    Loads clean shopnesia dataset.
    Returns: pandas DataFrame or None
    """
    if not os.path.exists(file_path):
        return None
    try:
        df = pd.read_csv(file_path)
        # Standardize date format if order_date column exists
        if 'order_date' in df.columns:
            df['order_date'] = pd.to_datetime(df['order_date'])
            df['year'] = df['order_date'].dt.year
            
            # Map Indonesian month names
            month_map = {
                1: 'Januari', 2: 'Februari', 3: 'Maret', 4: 'April',
                5: 'Mei', 6: 'Juni', 7: 'Juli', 8: 'Agustus',
                9: 'September', 10: 'Oktober', 11: 'November', 12: 'Desember'
            }
            df['month_num'] = df['order_date'].dt.month
            df['month'] = df['month_num'].map(month_map)
            
        return df
    except Exception as e:
        st.error(f"Error loading CSV file: {e}")
        return None
