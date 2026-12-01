import streamlit as st

st.set_page_config(page_title="첫 앱", layout="centered")
# page_title : 홈페이지 타이틀(탭에 나오는 이름)
# layout : 홈페이지 레이아웃 설정

# centered > 본문 요소를 화면 중앙에 고정된 좁은 폭(약 730px)으로 배치
# wide > 좌우 여백을 최소화하고 브라우저 전체 가로폭을 모두 사용
# None(기본) > 설정을 지정하지 않으면 기본적으로 "centered"와 동일하게 동작함

st.title("나의 첫 streamlit 앱")

st.write("파이썬으로 만든 웹 화면입니다.")
st.write("계산 결과: ", 8000*3)