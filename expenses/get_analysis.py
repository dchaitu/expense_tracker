import streamlit as st
import plotly.express as px
import pandas as pd

def get_analysis(df):
    if df.empty:
        st.info("No data yet. Add some expenses first!")
    else:
        st.metric("Total Spent", f"₹{df['Amount'].sum():,.2f}")
        st.metric("No. of Transactions", len(df))

        fig1 = px.pie(df, names="Category", values="Amount", title="Spending by Category")
        st.plotly_chart(fig1)

        df["Month"] = pd.to_datetime(df["Date"]).dt.strftime("%b %Y")
        monthly = df.groupby("Month")["Amount"].sum().reset_index()
        fig2 = px.bar(monthly, x="Month", y="Amount", title="Monthly Spending")
        st.plotly_chart(fig2)