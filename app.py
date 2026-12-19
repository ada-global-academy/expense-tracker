"""Personal Expense Tracker (Streamlit).

Run it locally from the project folder:
    streamlit run app.py
"""

from datetime import date

import pandas as pd
import streamlit as st

# 1. Settings
CATEGORIES = ["Food", "Transport", "Housing", "Health",
              "Entertainment", "Education", "Other"]

st.set_page_config(page_title="Personal Expense Tracker")

# 2. Memory: keeps the list while the app is open
if "expenses" not in st.session_state:
    st.session_state.expenses = []

# 3. Title and input form
st.title("Personal Expense Tracker")
st.write("Record your expenses and see where your money goes.")

with st.form("expense_form", clear_on_submit=True):
    description = st.text_input("What did you buy?")
    category = st.selectbox("Category", CATEGORIES)
    amount = st.number_input("Amount", min_value=0.0, step=0.5, format="%.2f")
    expense_date = st.date_input("Date", value=date.today())
    submitted = st.form_submit_button("Add expense")

# 4. Save a new expense
if submitted:
    if not description.strip():
        st.warning("Please describe the expense.")
    elif amount <= 0:
        st.warning("The amount must be greater than zero.")
    else:
        st.session_state.expenses.append(
            {
                "Date": expense_date,
                "Description": description.strip(),
                "Category": category,
                "Amount": float(amount),
            }
        )
        st.success("Expense added!")

# 5. Show the results
st.divider()

if not st.session_state.expenses:
    st.info("No expenses yet. Add one above.")
else:
    df = pd.DataFrame(st.session_state.expenses)

    st.subheader("Your expenses")
    st.dataframe(df, width="stretch", hide_index=True)

    total = df["Amount"].sum()
    st.metric("Total spent", f"{total:,.2f}")

    st.subheader("Spending by category")
    st.bar_chart(df.groupby("Category")["Amount"].sum())

    st.download_button(
        "Download as CSV",
        data=df.to_csv(index=False),
        file_name="expenses.csv",
        mime="text/csv",
    )

    if st.button("Clear all expenses"):
        st.session_state.expenses = []
        st.rerun()
