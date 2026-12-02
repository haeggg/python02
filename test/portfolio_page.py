import pandas as pd
import streamlit as st

import sys
import json

from pathlib import Path
from llama_index.core import SimpleDirectoryReader

from common import clean_quantities, quote, sum_values, parse_sales, summarize
from helpers import sample_documents, lexical_answer



def profile(**kwargs):
    return kwargs







# 3번 (완성)
# 자료구조·집합 연산·JSON·컴프리헨션 로직 구현
# 포트폴리오의 상품 정렬, 비교, 정산 리포트, 데이터 직렬화에 쓰일 핵심 자료구조 로직을 구현


# 3번 - 1
# 상품 목록을 sorted(..., key=lambda item: item[1], reverse=True)로 정렬하고,
# 인덱싱/슬라이싱(items[0], items[-1], items[:3])으로 최고가·최저가·추천 TOP 3를 추출

# 상품 목록 설정
items = sorted([("book", 12000), ("note", 8000), ("pen", 1500), ("bag", 25000), ("cup", 6000)])

# 최고가
print(items[0])

# 최저가
print(items[-1])

# 추천 top3
print(items[:3])


# 3번 - 2
# 보유 상품 집합과 관심 상품 집합의 교집합(&), 차집합(-), 합집합(|)을 구해 sorted()로 정렬

# 보유 상품 집합. 관심 상품 집합 설정
owned_items = {"book", "pen", "note"}
wish_items = {"pen", "bag", "cup", "book"}

# 교집합
print(sorted(owned_items & wish_items))

# 차집합
print(sorted(owned_items - wish_items))

# 합집합
print(sorted(owned_items | wish_items))


# 3번 - 3
# 수량 목록에서 0 이하를 제외한 금액 리스트(리스트 컴프리헨션)와 "1", "2" 키를 갖는
# 정산 리포트(딕셔너리 컴프리헨션)를 만들고, json.dumps(..., ensure_ascii=False)와
# json.loads()로 직렬화·복원을 검증

# 수량 목록 설정
quantity_list = [2, 3, 0, -1, 1, "abc", "ㅜ"]

# 정산 리포트 설정
values, errors = clean_quantities(quantity_list)
totals = [quantity * 3000 for quantity in values]


print("> 기존 수량 리스트: ", quantity_list)
print("> 정상 수량 리스트: ", values)
print("> 각 건의 금액 리스트: ", totals)

print("---------------------------------------------------")

report = {str(i + 1): value for i, value in enumerate(totals)}
print("> 정산 리포트: ", report)


# JSON
text = json.dumps(report, ensure_ascii=False)

print("")
print("정보를 json으로 내보냈습니다.")

print("---------------------------------------------------")

print("[정보 요약]")

print("")
print("- JSON 저장된 값: ", json.loads(text))







# 4번 (완성)
# 콘솔 진입점 및 메뉴 루프(0~6번) 구현 


# 4번 - 1
# 시작 시 프로그램 이름, 수업 시간(60), sys.executable을 출력

print("=== 웹 포트폴리오 프로그램 ===")
print("")

print("> 수업 시간: ", 60)
print("> 실행기 정보: ", sys.executable)

# 4번 - 2
# while True:와 if / elif / else로 1~6번 메뉴와 0번(break 종료) 메뉴를 구성하고,
# profile(**kwargs) 및 튜플 언패킹(x, y = (10, 20))을 반영


while (True):

    print("")
    print("1. 상품 목록 보기 (가격 정렬)")
    print("2. 주문 담기 및 견적 계산")
    print("3. 수량 일괄 정산 리포트(컴프리헨션)")
    print("4. 보유 vs 관심 상품 비교 (집합 연산)")
    print("5. 주문 내역 JSON 저장 및 불러오기")
    print("6. 회원 프로필 / 추가 메모 등록 (**kwargs)")
    print("0. 종료")

    print("")
    pickmenu = input("> 메뉴 선택: ").strip()
    menunum = int(pickmenu)

    if (menunum == 1):
        print("1. 상품 목록 보기 (가격 정렬)")

    elif (menunum == 2):
        print("2. 주문 담기 및 견적 계산")
        print("")

        user_name = input("> 사용자 이름: ").strip()
        
        onoff1 = True
        
        while onoff1 :
            input_bool = input("> 회원 여부(y/n): ").strip()
        
            if input_bool == "y":
                user_bool = True
                onoff1 = False
        
            elif input_bool == "n":
                user_bool = False
                onoff1 = False
        
            else:
                print("잘못 입력하셨습니다. 다시 입력해 주세요.")
        
            buy_product = input("> 주문할 상품 (구분 기호 ,): ").strip().split(",")
        
            onoff2 = True
        
            while(onoff2):
                try:
                    input_quantity = input("> 주문할 수량: ").strip()
                    product_quantity = int(input_quantity)
                    onoff2 = False
        
                except ValueError:
                    print("잘못 입력하였습니다. 정수를 입력해 주세요.")
        
            print("---------------------------------------------------")
        
            is_member = True
            price = 3000
        
            total = price * product_quantity
        
            if total >= 30000 and is_member:
                print("> 주문 상품: ", buy_product)
                print("> 총 결제 금액: ", sum_values(quote(price, product_quantity, shipping=0)))
        
                total_price = sum_values(quote(price, product_quantity, shipping=0))
        
                print("")
                print(f": 상품 금액 {total}원으로 무료배송입니다.")
        
            else:
                print("> 주문 상품: ", buy_product)
                print("> 총 결제 금액: ", sum_values(quote(price, product_quantity)))
        
                total_price = sum_values(quote(price, product_quantity))
                    
                print("")
                print(f": 상품 금액 {total}원으로 배송비 3,000원 추가됩니다.")

    elif (menunum == 3):
        print("3. 수량 일괄 정산 리포트(컴프리헨션)")

    elif (menunum == 4):
        print("4. 보유 vs 관심 상품 비교 (집합 연산)")

    elif (menunum == 5):
        print("5. 주문 내역 JSON 저장 및 불러오기")

    elif (menunum == 6):
        print("6. 회원 프로필 / 추가 메모 등록 (**kwargs)")
        print("")

        #profile(**kwargs)

        try:
            print("")
        
            if user_bool == True:
                user_info = "일반회원"

            else:
                user_info = "비회원"
                            
            user_profile = profile(name = user_name, level = "0", info = user_info)
                
            print("> 입력된 사용자 정보: ", user_profile)
            print("> 사용자 정보가 저장되었습니다.")
                        
        except:
            print("")
            print("정보를 등록할 수 없습니다.")

        #튜플 언패킹
        x, y = (10, 20)
        print("- 언패킹 x: ", x)
        print("- 언패킹 y: ", y)

        
        
    
    elif (menunum == 0):
        print("0. 종료")

        break

    else:
        print("해당 메뉴 번호가 없습니다. 다시 입력해 주세요.")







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







#9번
# 문서 업로드 검증 및 근거 기반 질의응답(helpers.py / LlamaIndex) 연동
# .txt 또는 .pdf 규정·안내 문서를 불러와 질문에 답하고 근거를 표시하는 기능을 포트폴리오에 통합


# 9번 - 1
# 파일 개수(최대 3개), 확장자(.txt/.pdf), 크기(MAX_BYTES = 2_000_000),
# 암호화·페이지 수(10페이지 이하), 텍스트 추출 여부(스캔 PDF 안내)를 검증하고
# SimpleDirectoryReader 또는 PdfReader로 문서를 로드

try:
    documents = []

    folder = Path(__file__).resolve().parents[1] / "data" / "policies"
    files = sorted(str(path) for path in folder.glob("*.txt"))

    documents += SimpleDirectoryReader(
        input_files=files, encoding="utf-8", errors="strict"
    ).load_data()

    root = Path(__file__).resolve().parents[1] / "data"

    documents += SimpleDirectoryReader(
        input_files=[str(root / "sample_policy.pdf")]
    ).load_data()

    print("문서 수: ", len(documents))

except:
    print("")

# 9번 - 2
# 질문에 대한 답변과 함께 근거 문서명·발췌(sources)를 표시하고,
# 자료에 근거가 없는 질문에는 추측 대신 찾을 수 없다는 안내를 반환하도록 구현

documents = sample_documents()

result = lexical_answer(documents, "반품 기한")

print(result["answer"])
print([source["name"] for source in result["sources"]])

unknown = lexical_answer(documents, "화성 중력")
print(unknown["answer"])

