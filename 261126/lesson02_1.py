import streamlit as st

st.set_page_config(page_title="과정 소개", layout="wide")

st.title("과정 소개")
tab1, tab2 = st.tabs(["Python", "Streamlit"])

with tab1:
    st.subheader("20시간")
    st.markdown("- 변수와 자료형\n- 함수와 자료구조")

with tab2:
    st.subheader("20시간")
    st.markdown("- 위젯과 레이아웃\n- 데이터 대시보드")

with st.expander("수업 규칙 보기"):
    # expander 토글처럼 레이아웃 설정 가능
    st.write("코드는 저장한 뒤 실행합니다.")

st.sidebar.info("총 60시간 과정")
# info 파란색 배경에 글씨 표시