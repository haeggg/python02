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

