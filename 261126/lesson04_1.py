import pandas as pd
import streamlit as st

st.title("월별 방문자")
df = pd.DataFrame({"month": ["1월", "2월", "3월", "4월"],
                   "visitors": [120, 150, 90, 180]})

st.dataframe(df, hide_index=True)
st.line_chart(df.set_index("month")["visitors"])
# line_chart : 선 그래프
# set_index : (인덱스 설정)[그래프 설정]

st.metric("최대 방문", f"{df['visitors'].max()}명")     # max 최대값
st.write("평균: ", df["visitors"].mean())              # mean 평균값