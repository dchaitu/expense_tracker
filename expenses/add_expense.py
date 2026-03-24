import os

import streamlit as st
import pandas as pd
from datetime import date

from constants import CATEGORIES, FILE


def add_expense(df):
    with st.form("add_form"):
        d    = st.date_input("Date", value=date.today())
        cat  = st.selectbox("Category", CATEGORIES)
        amt  = st.number_input("Amount (₹)", min_value=0.0, step=10.0)
        note = st.text_input("Note (optional)")
        if st.form_submit_button("Add Expense"):
            new_row = pd.DataFrame([{"Date": d, "Category": cat, "Amount": amt, "Note": note}])
            df = pd.concat([df, new_row], ignore_index=True)
            save_data(df)
            st.success("Expense added!")

def save_data(df):
    os.makedirs("data", exist_ok=True)
    df.to_csv(FILE, index=False, date_format="%Y-%m-%d")