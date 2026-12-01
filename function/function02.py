
# 매개변수
def print_numbers(a,b,c):
    print(a)
    print(b)
    print(c)

print_numbers(10,20,30)

# a,b,c=10,20,30

list1 = [10,20,30]
print(list1)
print(*list1)   # 언패킹    *을 붙이면 라스트 포장을 풀기

#print_numbers(list1)
print_numbers(*list1)

# 가변 인수
def print_all(*args):
    print(args, type(args))
    for arg in args:
        print(arg, end=" ")
    print()

print_all(10)
print_all(10,20,30)
print_all(*list1)   #[10,20,30] -> 10,20,30

# 매개변수로 넘어온 모든 숫자의 총합
def total(*nums):
    sum = 0
    for num in nums:
        sum = sum+num
    return sum

print(total(10,20))
print(total(10,20,30,40,50))

# 키워드 인수
def personal_info(name, age, address):
    print('이름', name)
    print('나이', age)
    print('주소', address)

personal_info('김보석', 33, '바보광역시 멍청구 보석로 33-90')
personal_info(age=33, name='김보석', address='바보광역시 멍청구 보석로 33-90')

# 딕셔너리 언패킹 ** 포장 풀기
x = {'name':'정보석', 'age':'14', 'address':'바보광역시 울보구 보석로 14'}
print(x)
#print(**x)
#name, age, address = **a
personal_info(**x)  # 'name':'정보석', 'age':'14', 'address':'바보광역시 울보구 보석로 14'

def personal_info2(**kwargs):   # 가변인수로 전달받아서 딕셔너리 형태로 활용
    for key, valye in kwargs.items():
        print(key, valye)

personal_info2(age=33, name='김보석', address='바보광역시 멍청구 보석로 33-90')
personal_info2(age=33, name='김보석', int='babo', iq=90)


# 매개변수 기본값 지정
def greet(name, msg = '멍청이'):
    print(name, msg)

greet('김보석', '히히..')
greet('김보석')

# 기본값 매개변수를 뒤로
# def greet2(msg = '바보', name):
#     print(name, msg)

# greet2('이보석')

#       가변인수    키워드 지정인수  sep,end 기본값 설정된 상태
print(1,2,3,4, sep='-', end=' ')

# 할인 가격 계산
def price_discount(price, rate=0.1, coupon=0):
    return price-int(price*rate) - coupon

print(price_discount(10000))
print(price_discount(10000, 0.2))
print(price_discount(10000, 0.2, 500))
print(price_discount(10000, coupon=1500))
