import streamlit as st
import pandas as pd

st.title("📊 Business Tracker")

# ---------------- SESSION STATE ----------------
if "clients" not in st.session_state:
    st.session_state.clients = {}

# ---------------- SIDEBAR ----------------
st.sidebar.header("Add Data")

client_name = st.sidebar.text_input("Client name")

# Expenses
expense_title = st.sidebar.text_input("Expense title")
expense_amount = st.sidebar.number_input("Expense amount", step=1.0)

# Sales
product = st.sidebar.text_input("Product name")
sale_amount = st.sidebar.number_input("Product amount", step=1.0)

# ---------------- ADD EXPENSE ----------------
if st.sidebar.button("Add Expense"):

    client_name = client_name.strip()

    if not client_name:
        st.error("Please enter a client name")

    elif not expense_title:
        st.error("Enter expense title")

    else:
        if client_name not in st.session_state.clients:
            st.session_state.clients[client_name] = {
                "expenses": [],
                "sales": []
            }

        st.session_state.clients[client_name]["expenses"].append({
            "title": expense_title,
            "amount": expense_amount
        })

        st.success("Expense added")

# ---------------- ADD SALE ----------------
if st.sidebar.button("Add Sale"):

    client_name = client_name.strip()

    if not client_name:
        st.error("Please enter a client name")

    elif not product:
        st.error("Enter product name")

    else:
        if client_name not in st.session_state.clients:
            st.session_state.clients[client_name] = {
                "expenses": [],
                "sales": []
            }

        st.session_state.clients[client_name]["sales"].append({
            "title": product,
            "amount": sale_amount
        })

        st.success("Sale added")

# ---------------- OVERVIEW ----------------
st.header("📈 Overview")

total_expenses_all = 0
total_sales_all = 0

for data in st.session_state.clients.values():
    total_expenses_all += sum(e["amount"] for e in data["expenses"])
    total_sales_all += sum(s["amount"] for s in data["sales"])

profit_all = total_sales_all - total_expenses_all

col1, col2, col3 = st.columns(3)
col1.metric("Expenses", total_expenses_all)
col2.metric("Sales", total_sales_all)
col3.metric("Profit", profit_all)

# ---------------- BUILD DATAFRAMES ----------------
all_expenses = []
all_sales = []

for client, data in st.session_state.clients.items():

    for e in data["expenses"]:
        all_expenses.append({
            "client": client,
            "title": e["title"],
            "amount": e["amount"]
        })

    for s in data["sales"]:
        all_sales.append({
            "client": client,
            "title": s["title"],
            "amount": s["amount"]
        })

df_expenses = pd.DataFrame(all_expenses)
df_sales = pd.DataFrame(all_sales)

# ---------------- EXPENSE CHART ----------------
st.header("💸 Expenses by Category")

if not df_expenses.empty:

    st.dataframe(df_expenses)

    exp_chart = df_expenses.groupby("title")["amount"].sum()
    st.bar_chart(exp_chart)

else:
    st.info("No expenses yet")

# ---------------- SALES CHART ----------------
st.header("📊 Sales by Product")

if not df_sales.empty:

    st.dataframe(df_sales)

    sales_chart = df_sales.groupby("title")["amount"].sum()
    st.bar_chart(sales_chart)

else:
    st.info("No sales yet")

# ---------------- CLIENT BREAKDOWN ----------------
st.header("📁 Clients")

for client, data in st.session_state.clients.items():

    st.subheader(client)

    expenses = data["expenses"]
    sales = data["sales"]

    total_expense = sum(e["amount"] for e in expenses)
    total_sales = sum(s["amount"] for s in sales)

    profit = total_sales - total_expense

    st.write("Expenses:", total_expense)
    st.write("Sales:", total_sales)
    st.write("Profit:", profit)

    # Optional: show detailed tables
    if expenses:
        st.write("Expense details:")
        st.dataframe(pd.DataFrame(expenses))

    if sales:
        st.write("Sales details:")
        st.dataframe(pd.DataFrame(sales))