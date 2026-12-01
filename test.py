import streamlit as st

st.title("배송비 계산")

region = st.selectbox("지역", ["서울", "지방", "제주"])
# selectbox : 선택 값 묶음
weight = st.slider("무게(kg)", min_value=1, max_value=20, value=1)
# silder : 슬라이더
express = st.checkbox("빠른 배송")
# checkbox : 체크박스

fee = {"서울" : 3000, "지방": 4000, "제주": 5000}[region]

if weight > 5:
    fee += 1000

if express:
    fee += 2000
# express의 체크박스가 활성화 되면 ~

st.metric("배송비", f"{fee:,}원")
