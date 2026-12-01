# 소규모 예약 · 신청 현황 보드

import pandas as pd
import streamlit as st

from pathlib import Path
from common import parse_sales, summarize


# 페이지 타이틀 설정
st.set_page_config(page_title="소규모 예약·신청 현황 보드")


# 기본 환경 설정
st.title("✅소규모 예약·신청 현황 보드")
st.write("예약 현황과 소규모 예약 신청을 할 수 있는 사이트입니다.")


#