# main.py

import streamlit as st
from etherscan import fetch_wallet_transactions
from utils import preprocess_transactions, export_to_csv
from clustering import detect_clusters
from graph_visualizer import create_network_graph
import plotly.express as px

st.set_page_config(page_title="CryptoGuard: Etherscan Analyzer", layout="wide")
st.title("CryptoGuard: Wallet Behavior Analyzer (Etherscan API)")

wallet = st.text_input("Enter Wallet Address:", placeholder="0x...")

if st.button("Analyze Transactions"):
    if wallet:
        try:
            transactions = fetch_wallet_transactions(wallet)
            df = preprocess_transactions(transactions)

            st.subheader("Raw Transactions")
            st.dataframe(df)

            st.subheader("ETH Transfer Timeline")
            fig = px.line(df, x="timeStamp", y="value", title="ETH Transfers Over Time")
            st.plotly_chart(fig)

            st.subheader("Cluster Detection")
            clustered_df = detect_clusters(df)
            st.dataframe(clustered_df)
            fig2 = px.scatter(clustered_df, x="timeStamp", y="value", color="cluster", title="Clustered Transfers")
            st.plotly_chart(fig2)

            st.subheader("Network Graph")
            fig3 = create_network_graph(df)
            st.plotly_chart(fig3)

            st.subheader("⬇Export Data")
            export_to_csv(df)

        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("Please enter a wallet address.")
