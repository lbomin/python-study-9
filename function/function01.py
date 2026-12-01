
# 함수

# 함수정의 def 함수명():

def bosuk():
    """김보석은 바보입니다."""
    print('김보석 바보!')

# 함수 호출
bosuk()
bosuk()

# babo()  함수 정의 이전에서 호출 불가
def babo():
    print('바보석')

babo()

def empty():
    pass    # 함수안에 내용이 없으면 오류 발생하니 pass라도 입력

def aaa(a, b):  # 매개변수 parameter 있는 함수
    print(a + b)

aaa(10, 20)         # 인수 argument
aaa(1.5, 2.5)
aaa('바보', '멍청이')
# aaa('보석이 몇살?' ,33)   '보석이 몇살?' + str(33)

# docsring 함수 설명(함수 첫 줄 문자열)
def multiply(a, b):
    """a, b  두 수를 곱해서 출력하는 함수"""
    print(a * b)

multiply(3, 5)
print(multiply.__doc__) # 함수설명
help(multiply)

help(bosuk)

# return 존재하는 함수
def add2(a, b):
    return a+b

r1 = add2(10, 20)
print(r1)
print(add2(10, 20) + 50)

r2 = aaa(5, 6)
print(r2)   # None return 이 없는 함수

def check(n):
    if n < 0:
        return '음수'

    print(n)
    return '0 또는 양수'
    print(n, 'return 뒤')

print(check(-5), check(67))

# 값 여려개 반환
def add_sub(a, b):
    return a+b, a-b

print( add_sub(5, 3) )
aaa, sub = add_sub(5, 3)
print(aaa, sub)

# 함수 호출
# 해다 함수 실행해서 이동 -> 함수 실행이 모두 끝 -> 함수를 호출했던 위치로 돌아와서 이어 살행

def mul(a,b):
    c = a*b
    return c

def add_mul(a,b):
    c=a+b
    d=mul(a,b)
    return c, d

print(add_mul(4,6))

# Bmi 지수 계산 함수
def bmi(weight, height_cm):
    h=height_cm / 100
    return round(weight / (h*h),1)

print(bmi(110, 175))