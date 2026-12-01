import pandas as pd
import streamlit as st

st.title("월별 방문자")
df = pd.DataFrame({"month": ["1월", "2월", "3월", "4월"],
                   "visitors": [120, 150, 90, 180]})

st.dataframe(df, hide_index=True)
st.line_chart(df.set_index("month")["visitors"])
st.metric("최대 방문", f"{df['visitors'].max}명")
st.write("평균: ", df["visitors"].mean())
