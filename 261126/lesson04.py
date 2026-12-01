import pandas as pd
import streamlit as st

st.title("상품별 매출")

rows= [
    {"product" : "book", "quantity" : 2, "price" : 12000},
    {"product" : "pen", "quantity" : 5, "price" : 1500}
]

df = pd.DataFrame(rows)
df["revenue"] = df["quantity"] * df["price"]

st.dataframe(df, hide_index = True)
# dataframe : 표 형식으로 값 출력
# hide_index 이 True 이면 인덱스 숨김 / False이면 인덱스도 함께 출력

st.bar_chart(df.set_index("product")["revenue"])
# bar_chart: 막대 그래프 형식으로 값 출력

st.metric("총매출", f"{int(df['revenue'].sum()):,}원")