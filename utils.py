# utils.py

import pandas as pd
import streamlit as st

def preprocess_transactions(transactions):
    df = pd.DataFrame(transactions)
    df['value'] = pd.to_numeric(df['value'], errors='coerce')
    df['timeStamp'] = pd.to_datetime(df['timeStamp'], unit='s', errors='coerce')
    df = df.dropna()
    return df

def export_to_csv(df):
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="⬇Download CSV",
        data=csv,
        file_name="etherscan_data.csv",
        mime="text/csv"
    )
