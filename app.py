import streamlit as st
import pandas as pd
import os

from constants import FILE
from expenses.add_expense import add_expense
from expenses.get_analysis import get_analysis


def load_data():
    if os.path.exists(FILE):
        return pd.read_csv(FILE, parse_dates=["Date"])
    return pd.DataFrame(columns=["Date", "Category", "Amount", "Note"])

    if not os.path.exists(FILE):
        print("📁 No expenses file found. A new one will be created when you add your first expense.")
        return pd.DataFrame(columns=COLUMNS)



st.set_page_config(page_title="Expense Tracker")
st.title("Expense Tracker")

df = load_data()
page = st.sidebar.radio("Navigate", ["Add Expense", "View Expenses", "Analytics"])

# ── ADD ──────────────────────────────────────────
if page == "Add Expense":
    add_expense(df)


# ── VIEW ─────────────────────────────────────────
elif page == "View Expenses":
    st.dataframe(df.sort_values("Date", ascending=False), use_container_width=True)
    csv = df.to_csv(index=False).encode()
    st.download_button("📥 Download CSV", csv, "expenses.csv", "text/csv")

# ── ANALYTICS ────────────────────────────────────
elif page == "Analytics":
    get_analysis(df)