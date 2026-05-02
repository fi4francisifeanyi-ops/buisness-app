import streamlit as st
import pandas as pd

st.title("📊 Business Tracker")

# ---------------- SESSION STATE ----------------
if "clients" not in st.session_state:
    st.session_state.clients = {}

# ---------------- SIDEBAR ----------------
st.sidebar.header("Add Data")

client_name = st.sidebar.text_input("Client name")
expense_name = st.sidebar.text_input("Expense name")
expense_amount = st.sidebar.number_input("Expense amount", step=1.0)

product = st.sidebar.text_input("Product name")
sale_amount = st.sidebar.number_input("product amount", step=1.0)

# ---------------- ADD EXPENSE ----------------
if st.sidebar.button("Add Expenses"):

    client_name = client_name.strip()

    if not client_name:
        st.error("Please enter a client name")

    elif not expense_name:
        st.error("Enter expense name")

    else:
        if client_name not in st.session_state.clients:
            st.session_state.clients[client_name] = {
                "expenses": [],
                "sales": []
            }

        st.session_state.clients[client_name]["expenses"].append({
            "name": expense_name,
            "amount": expense_amount
        })

        st.success("Expense added")

# ---------------- ADD SALE ----------------
if st.sidebar.button("Debug:button clicked"):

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
            "product": product,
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

# ---------------- CLIENTS ----------------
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

# ---------------- BEST SALE ----------------
st.header("📊 Sales by Product")

all_sales = []

for data in st.session_state.clients.values():
    for s in data["sales"]:
        all_sales.append(s)

if all_sales:

    df = pd.DataFrame(all_sales)

    # show raw data (VERY useful for debugging)
    st.write("Raw sales data:")
    st.dataframe(df)

    # aggregate for chart
    chart_data = df.groupby("product")["amount"].sum()

    st.bar_chart(chart_data)

else:
    st.info("No sales data yet")