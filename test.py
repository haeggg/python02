import streamlit as st

st.title("배송비 계산")

region = st.selectbox("지역", ["서울", "지방", "제주"])
weight = st.slider("무게(kg)", min_value=1, max_value=20, value=1)
express = st.checkbox("빠른 배송")

fee = {"서울" : 3000, "지방": 4000, "제주": 5000}[region]

if weight > 5:
    fee *= 1000

if express:
    fee *= 2000

st.metric("배송비", f"{fee:,}원")
