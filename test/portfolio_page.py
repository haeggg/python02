import pandas as pd
import streamlit as st

from pathlib import Path

from common import parse_sales, summarize










# 5번 (완성)
# Streamlit 페이지 설정, 다단 레이아웃 및 session_state 초기화


# 5번 - 1
# st.set_page_config(page_title=..., layout="wide"), st.title,
# st.markdown, st.sidebar, st.columns를 역할에 맞게 배치하세요.

st.set_page_config(page_title="웹 포트폴리오 페이지", layout="wide")

st.title("웹 포트폴리오 페이지")
st.markdown("**페이지 설명**: 261202 시험을 위한 streamlit 페이지입니다.")


# 5번 - 2
# if "..." not in st.session_state: 패턴으로 현장 주문 목록(pos_orders), 대화 이력
# (messages), 최근 확정 결과 등을 한 번만 초기화하고 초기화 버튼 기능을 구현하세요. 

# pos_orders / messages 초기화
if "pos_orders" not in st.session_state:
    st.session_state.pos_orders = []

if "messages" not in st.session_state:
    st.session_state.messages = []

#초기화 버튼 기능 구현
if st.button("st.session_state 초기화"):
    st.session_state.pos_orders = []
    st.session_state.messages = []







# 6번 (완성)
# 사이드바 데이터 로드 및 @st.cache_data + spinner 적용


# 6번 - 1
# 업로드 파일이 있으면 parse_sales(uploaded.getvalue())로 검증하고,
# 없으면 data/sales.csv 또는 기본 리스트로 base_rows를 만든 뒤
# all_rows = base_rows + st.session_state.pos_orders를 구성하세요. 

st.sidebar.header("데이터 관리")
uploaded = st.sidebar.file_uploader("추가 매출 CSV 업로드(UTF-8)", type=["csv"])

if uploaded is None:
    
    sample = Path(__file__).resolve().parent / "data" / "sales.csv"
    
    if sample == True: 
        base_rows = parse_sales(sample.read_bytes())
    else:
        base_rows = [{"product": "book", "quantity" : 2, "price" : 12000}, {"product": "pen", "quantity": 5, "price": 1500}]
            
else:
    try:
        base_rows = parse_sales(uploaded.getvalue())
                        
    except ValueError as exc:
        st.sidebar.error(str(exc))


all_rows = base_rows + st.session_state.pos_orders


# 6번 - 2
# @st.cache_data(ttl=60)를 적용한 요약 캐시 함수를 만들고,
# "요약 캐시 초기화" 버튼의 .clear() 동작과
# with st.spinner("..."): 처리 상태 표시 및 session_state와의 역할 분리를 구현

@st.cache_data(ttl=60)

def get_cached_summary(rows):
    return summarize(rows)

if st.button("요약 캐시 초기화"):
    with st.spinner("캐시 초기화 중"):
        get_cached_summary.clear()
    st.sidebar.success("캐시를 초기화했습니다.")








tab1, tab2 = st.tabs(["매출 대시보드", "POS 주문 입력 및 매출 도우미 챗봇"])


# 7번 (완성)
# 매출 대시보드 탭: 필터링·파생 열·지표·표·차트 연동

# 선택한 상품 필터에 따라 요약 지표, 표, 차트가 함께 갱신되는 대시보드 탭을 구현하세요


with tab1:

    # 7번 - 1-1
    # ["전체"] + sorted({row["product"] for row in all_rows}) 선택지로
    # 필터링된 데이터(filtered)를 만들기
    
    selected = st.selectbox("조회할 상품 선택", ["전체"] + sorted({row["product"] for row in all_rows}))

    filtered = all_rows if selected == "전체" else[
        r for r in all_rows if r["product"] == selected
    ]

    summary = get_cached_summary(filtered)

    # 7번 - 1-2
    # st.columns(3)에 총매출·총 판매 수량·거래 건수 st.metric을 출력
    
    col1, col2, col3 = st.columns(3)
    
    col1.metric("총매출", f"{summary['revenue']:,}원")
    col2.metric("총 판매 수량", f"{summary['quantity']:,}개")
    col3.metric("거래 건수", f"{len(filtered)}건")

    # 7번 - 2
    # pd.DataFrame(filtered)에 파생 열(subtotal = quantity * price)을 추가해
    # st.dataframe(..., use_container_width=True, hide_index=True)과
    # st.bar_chart(...)로 시각화하고, 데이터가 비어 있을 때의 안내 메시지를 처리

    left, right = st.columns(2)
    
    with left:
        st.subheader("상세 거래 내역")
    
        if filtered is None:
            st.info("표시할 데이터가 없습니다.")
        
        else:
            df = pd.DataFrame(filtered)
            df["subtotal"] = df["quantity"] * df["price"]      
            st.dataframe(df, use_container_width = True, hide_index = True)
                
    with right:
        st.subheader("상품별 매출 비중")
    
        if summary["by_product"]:
            st.bar_chart(summary["by_product"])
        else:
            st.info("표시할 데이터가 없습니다.")







# 8번
# POS 주문 입력 폼(st.form) 및 매출 도우미 챗봇 탭 구현
# 현장 주문 등록 폼과 키워드 기반 매출 도우미 챗봇을 구현

with tab2:

    # 8번 - 1
    # st.form(..., clear_on_submit=True)로 상품명(1~40자), 수량, 단가를 입력받아 검증
    # 오류 시 안내 메시지를 출력하며 정상 입력 시 st.session_state.pos_orders에 추가

    st.subheader("현장 주문 등록")
    with st.form("pos_form", clear_on_submit=True):
    
        p_name = st.text_input("상품명(1~40자)")
    
        c1, c2 = st.columns(2)
        p_qty = c1.number_input("수량", min_value=1, max_value=1000, value=1)
        p_price = c2.number_input("단가(원)", min_value=100, max_value=1_000_000, value=5000, step=500)
    
        submitted = st.form_submit_button("주문 추가")
    
        if submitted:
            clean_name = p_name.strip()
    
            if not clean_name or len(clean_name) > 40:
                st.error("입력값이 잘못되었습니다. 다시 입력하세요.")
            
            st.session_state.pos_orders.append({"product": clean_name, "quantity": int(p_qty), "price": int(p_price)})

    # 8번 - 2
    # st.session_state.messages를 st.chat_message로 렌더링
    # st.chat_input 질문에 대해
    # 총매출·인기 상품(max(..., key=lambda x: x[1]))·수량/건수 규칙으로 응답을 생성해
    # 이력에 저장

    st.subheader("💬매출 도우미 챗봇")
    prompt = st.chat_input("질문을 입력하세요.")

    # 질문 저장
    if prompt and prompt.strip():

        for role, content in [("user", prompt)]:
            st.session_state.messages.append({"role": role, "content": content})
            with st.chat_message(role):
                st.write(content)

    # 질문에 대한 답 생성
    
    total_summary = get_cached_summary(all_rows)

    # 질문 키워드에 맞는 답 설정
    if prompt and prompt.strip():

        reply = "질문에 대한 답변이 등록되지 않았습니다. 총매출, 인기 상품, 수량/건수 키워드를 포함해 다시 질문해 주세요!"

        if "총매출" in prompt:
            reply = f"현재 누적 총 매출은 **{total_summary['revenue']:,}원**입니다."

        elif "인기 상품" in prompt:
            best = max(total_summary["by_product"].items(), key=lambda x: x[1])
            reply = f"매출 1위 상품은 **{best[0]}**이며, 총 **{best[1]:,}원**의 매출을 기록했습니다."

        elif "수량" in prompt or "건수" in prompt:
            reply = f"총 거래 건수는 **{len(all_rows)}건**, 총 판매 수량은 **{total_summary['quantity']:,}개**입니다."

        #답변 저장 후 출력
        for role, content in [("assistant", reply)]:
                    st.session_state.messages.append({"role": role, "content": content})
                    with st.chat_message(role):
                        st.write(content)




