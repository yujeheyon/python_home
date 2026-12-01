import streamlit as st
import pandas as pd

st.set_page_config(page_title = "가계부 및 월간 지출 분석", layout = "wide")
st.title("💰나의 가계부")

# date,type,category,description,amount
df = pd.read_csv("../data/household_ledger.csv")


tab1, tab2, tab3 = st.tabs(["📊대시보드", "📝거래 내역", "➕거래 추가"])
