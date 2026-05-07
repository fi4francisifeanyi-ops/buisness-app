import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

st.title("📊 Business Management Dashboard")

# ================= SESSION STATE =================
if "expenses" not in st.session_state:
    st.session_state.expenses = pd.DataFrame(columns=[
        "Client",
        "Category",
        "Expense Title",
        "Amount"
    ])

if "sales" not in st.session_state:
    st.session_state.sales = pd.DataFrame(columns=[
        "Client",
        "Product",
        "Amount"
    ])

# ================= EXPENSE ENTRY =================
st.header("💸 Enter Multiple Expenses")

expense_df = st.data_editor(
    pd.DataFrame(columns=[
        "Client",
        "Category",
        "Expense Title",
        "Amount"
    ]),
    num_rows="dynamic",
    use_container_width=True,
    key="expense_editor"
)

if st.button("Save Expenses"):

    st.session_state.expenses = pd.concat(
        [st.session_state.expenses, expense_df],
        ignore_index=True
    )

    st.success("Expenses Saved Successfully")

# ================= SALES ENTRY =================
st.header("💰 Enter Multiple Sales")

sales_df = st.data_editor(
    pd.DataFrame(columns=[
        "Client",
        "Product",
        "Amount"
    ]),
    num_rows="dynamic",
    use_container_width=True,
    key="sales_editor"
)

if st.button("Save Sales"):

    st.session_state.sales = pd.concat(
        [st.session_state.sales, sales_df],
        ignore_index=True
    )

    st.success("Sales Saved Successfully")

# ================= DASHBOARD =================
st.header("📈 Analytics Dashboard")

col1, col2 = st.columns(2)

# ---------- EXPENSE CHART ----------
with col1:

    st.subheader("Expenses by Category")

    if not st.session_state.expenses.empty:

        exp_group = (
            st.session_state.expenses
            .groupby("Category")["Amount"]
            .sum()
            .reset_index()
        )

        fig1 = px.pie(
            exp_group,
            names="Category",
            values="Amount",
            hole=0.4,
            title="Expense Distribution"
        )

        st.plotly_chart(fig1, use_container_width=True)

# ---------- SALES CHART ----------
with col2:

    st.subheader("Sales by Product")

    if not st.session_state.sales.empty:

        sales_group = (
            st.session_state.sales
            .groupby("Product")["Amount"]
            .sum()
            .reset_index()
        )

        fig2 = px.bar(
            sales_group,
            x="Product",
            y="Amount",
            text_auto=True,
            title="Sales Performance"
        )

        st.plotly_chart(fig2, use_container_width=True)

# ================= OVERVIEW =================
st.header("📋 Overview")

total_expenses = st.session_state.expenses["Amount"].sum()
total_sales = st.session_state.sales["Amount"].sum()
profit = total_sales - total_expenses

c1, c2, c3 = st.columns(3)

c1.metric("Total Expenses", f"{total_expenses:,.2f}")
c2.metric("Total Sales", f"{total_sales:,.2f}")
c3.metric("Profit", f"{profit:,.2f}")

# ================= ADVANCED CHARTS =================
st.header("📊 Advanced Analytics")

# ---------- CLIENT VS EXPENSES ----------
if not st.session_state.expenses.empty:

    client_exp = (
        st.session_state.expenses
        .groupby("Client")["Amount"]
        .sum()
        .reset_index()
    )

    fig3 = px.bar(
        client_exp,
        x="Client",
        y="Amount",
        title="Expenses Per Client",
        text_auto=True
    )

    st.plotly_chart(fig3, use_container_width=True)

# ---------- CLIENT VS SALES ----------
if not st.session_state.sales.empty:

    client_sales = (
        st.session_state.sales
        .groupby("Client")["Amount"]
        .sum()
        .reset_index()
    )

    fig4 = px.line(
        client_sales,
        x="Client",
        y="Amount",
        markers=True,
        title="Sales Per Client"
    )

    st.plotly_chart(fig4, use_container_width=True)

# ================= DATA TABLES =================
st.header("🧾 Records")

tab1, tab2 = st.tabs(["Expenses", "Sales"])

with tab1:
    st.dataframe(st.session_state.expenses, use_container_width=True)

with tab2:
    st.dataframe(st.session_state.sales, use_container_width=True)