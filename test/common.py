import csv
import io

FIELDS = ['product', 'quantity', 'price']

# 2번 - 1
# 입력 문자열의 앞뒤 공백(strip())을 제거하고 정수 변환 및 허용 범위를 검사
# 잘못된 값("abc", "ㅗ", 범위 이탈 등)에 대해 한글 메시지가 담긴 ValueError를 발생시키는 검증 함수

def clean_quantities(values):
    clean_quauntity, errors = [],[]
        
    for value in values:
        try:
            quantity = int(value)
            
            if not quantity > 0:
                raise ValueError("range")
                            
            clean_quauntity.append(quantity)
            
        except ValueError:
            #print("잘못된 값을 입력하셨습니다.(\"abc\", \"ㅗ\", 범위 이탈 등)")
            errors.append(value)
            
            return clean_quauntity, errors

# 2번 - 2-1
# quote(price, quantity, shipping=3000) 함수 구현

def quote(price, quantity, shipping=3000):
    total = price * quantity + shipping
    return total

# 2번 - 2-2
# sum_values(*args) 함수 구현

def sum_values(*args):
    return sum(args)


# 3번 - 1 + 2
# parse_sales(raw)와 summarize(rows)를 구현해
# CSV 바이트 검증(utf-8-sig, 크기 제한,
# 필수 열 ['product', 'quantity', 'price'], 행별 범위 검사)과
# 집계(revenue, quantity, by_product)를 처리

def parse_sales(raw):
    if len(raw) > 100_000:
        raise ValueError("파일은 100KB 이하로 준비하세요.")
    try:
        text = raw.decode('utf-8-sig')
        reader = csv.DictReader(io.StringIO(text), strict=True)

        if reader.fieldnames != FIELDS:
            raise ValueError("필수 열 순서: product.quantity.price")
        
        rows = []

        for number, source in enumerate(reader, 2):
            print(source)
            if len(rows) >= 1000:
                raise ValueError("데이터는 1000행 이하로 준비하세요.")
            if set(source) != set(FIELDS) or None in source.values():
                raise ValueError(f"{number}번째 레코드의 열을 확인하세요.")

            product = source['product'].strip()

            if not product or len(product) > 40:
                raise ValueError("상품명은 1~40글자입니다.")

            numeric = []

            for name in ('quantity', 'price'):
                value = source[name].strip()
                if not value.isascii() or not value.isdecimal():
                    raise ValueError(f"{name}에서 양의 정수를 입력하세요.")
                value = int(value)
                if not 1 <= value <= 1_000_000:
                    raise ValueError(f"{name}은 1~1000000 범위입니다.")
                numeric.append(value)

            rows.append(dict(product = product, quantity = numeric[0], price = numeric[1]))

        return rows
        
    except UnicodeDecodeError as exc:
        raise ValueError("UTF-8 CSV를 사용하세요.") from exc
    
    except csv.Error as exc:
        raise ValueError("CSV 형식을 확인하세요.") from exc


def summarize(rows):
    by_product = {}
    for row in rows:
        name = row["product"]
        by_product[name] = by_product.get(name, 0) + row["quantity"] * row["price"]

    return {'revenue':sum(by_product.values()),
        'quantity':sum(row['quantity'] for row in rows),
        'by_product':by_product}