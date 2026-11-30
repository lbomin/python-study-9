# 문제1)
# 파일 경로 'C:\\Users\\dojang\\AppData\\Local\\Programs\\Python\\Python36\\python.exe' 에서
# 파일 이름 'python.exe' 만 출력하세요. (split 사용)

print('문제 1')
moonja = 'C:\\Users\\dojang\\AppData\\Local\\Programs\\Python\\Python36\\python.exe'.split('\\')
print(moonja[8])
print('-'*50)

# 문제2)
# 문장을 입력 받아서
# - 공백을 제외한 글자 수
# - 단어 수
# - 'the' 가 몇 번 나오는지 (대소문자 구분 없이, 단어 단위)
# 를 출력하세요.

print('문제 2')
the_moonja = input('영어문자입력: ')
print('공백 제외 글자 수:', len(the_moonja.replace(' ', '')))
print('단어 수:', len(the_moonja.split()))
print('the 개수:', the_moonja.lower().split().count('the'))
print('-'*50)

# 문제3)
# 전화번호를 '010-1234-5678' 형식으로 입력 받아서
# 가운데 4자리를 **** 로 바꿔 출력하세요. → 010-****-5678

print('문제 3')
phone = input('전화번호 입력: ')
print(phone[:3] + '****' + phone[7:])
print('-'*50)

# 문제4)
# 상품명과 가격을 '상품명:가격' 형식으로 콤마로 구분해 입력 받아서
# 아래처럼 영수증 형태로 출력하세요.
# 입력 예) 사과:3000,우유:2500,빵:4200
# 출력 예)
# 사과          3,000원
# 우유          2,500원
# 빵            4,200원
# ------------------------
# 합계          9,700원

print('문제 4')
products = input('>>상품명:가격 입력<<: ').split(',')
total = 0

for i in products:
    name, price = i.split(':')
    price = int(price)
    total += price

    print(f'{name:<10}{price:>10,}원')

print('-'*24)
print(f'{"합계":<10}{total:>10,}원')
print('-'*50)