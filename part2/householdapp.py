import streamlit as st
import pandas as pd

st.set_page_config(page_title = "가계부 및 월간 지출 분석", layout = "wide")
st.title("가계부 & 월간 지출 분석")

df = pd.read_csv("../data/household_ledger.csv")


tab1, tab2, tab3 = st.tabs(["가계부", "지출 분석", "지출 내역 작성"])