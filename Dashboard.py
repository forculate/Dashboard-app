import streamlit as st
st.set_page_config(
    page_title="Sami Dashboard",
    page_icon="image",
    layout="wide"
)
import streamlit as st
import pandas as pd
from datetime import date
import os

st.set_page_config(page_title="Dashboard", layout="centered")

# --- Login System ---
st.title("🔐 Login Required")

# Predefined credentials
valid_username = "admin"
valid_password = "1234"

# Session state to track login
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == valid_username and password == valid_password:
            st.session_state.logged_in = True
            st.success("✅ Login successful!")
        else:
            st.error("❌ Invalid username or password.")
    st.stop()
with st.sidebar:
    st.image("your_logo.png", width=150)
    st.markdown("### Sami Analytics")
    st.markdown("Your trusted dashboard for smart decisions.")
    st.markdown("---")
    st.markdown("📞 03009280500")
    st.markdown("🌐 www.vpsmust.com")
# --- Dashboard Starts After Login ---
st.title("📊 Dashboard App")

csv_file = "dashboard_data.csv"

# --- Load Existing Data ---
if os.path.exists(csv_file):
    df = pd.read_csv(csv_file)
else:
    df = pd.DataFrame(columns=["Name", "Start Date", "End Date", "Remaining Days", "IP Address", "Amount Received", "Cost", "Profit"])

# --- Input Fields ---
st.subheader("📝 نیا ڈیٹا درج کریں")
name = st.text_input("نام")
start = st.date_input("شروع ہونے کی تاریخ")
end = st.date_input("ختم ہونے کی تاریخ")
ip = st.text_input("IP ایڈریس")
received = st.number_input("رقم وصول شدہ", min_value=0.0)
cost = st.number_input("لاگت", min_value=0.0)

profit = received - cost
remaining = (end - date.today()).days

st.write(f"💰 منافع: {profit}")
st.write(f"⏳ باقی دن: {remaining}")

if st.button("✅ ڈیٹا محفوظ کریں"):
    new_data = pd.DataFrame([[name, start, end, remaining, ip, received, cost, profit]], columns=df.columns)
    df = pd.concat([df, new_data], ignore_index=True)
    df.to_csv(csv_file, index=False)
    st.success("ڈیٹا کامیابی سے محفوظ ہو گیا!")

# --- Search Section ---
st.subheader("🔍 تلاش کریں (نام یا IP سے)")
search_term = st.text_input("تلاش کریں")

if search_term:
    results = df[df["Name"].str.contains(search_term, case=False, na=False) |
                 df["IP Address"].str.contains(search_term, case=False, na=False)]
    st.dataframe(results)

# --- Show All Data ---
st.subheader("📂 تمام محفوظ شدہ ڈیٹا")
st.dataframe(df)

# --- Edit/Delete Section ---
st.subheader("✏️ ریکارڈ کو اپڈیٹ یا حذف کریں")

if not df.empty:
    selected_index = st.number_input("ریکارڈ نمبر منتخب کریں (0 سے شروع ہوتا ہے)", min_value=0, max_value=len(df)-1, step=1)
    selected_row = df.iloc[selected_index]

    st.write("📌 منتخب شدہ ریکارڈ:")
    st.write(selected_row)

    edit_name = st.text_input("نیا نام", value=selected_row["Name"])
    edit_ip = st.text_input("نیا IP", value=selected_row["IP Address"])
    edit_received = st.number_input("نئی رقم", value=float(selected_row["Amount Received"]))
    edit_cost = st.number_input("نئی لاگت", value=float(selected_row["Cost"]))
    edit_profit = edit_received - edit_cost
    st.write(f"نیا منافع: {edit_profit}")

    if st.button("🔄 اپڈیٹ کریں"):
        df.at[selected_index, "Name"] = edit_name
        df.at[selected_index, "IP Address"] = edit_ip
        df.at[selected_index, "Amount Received"] = edit_received
        df.at[selected_index, "Cost"] = edit_cost
        df.at[selected_index, "Profit"] = edit_profit
        df.to_csv(csv_file, index=False)
        st.success("ریکارڈ اپڈیٹ ہو گیا!")

    if st.button("🗑️ حذف کریں"):
        df = df.drop(index=selected_index).reset_index(drop=True)
        df.to_csv(csv_file, index=False)
        st.success("ریکارڈ حذف ہو گیا!")
