
# set 세트 : 중복 없는 값 집합, 순서 없음

gajok = {'김보석', '정보현', '정보영', '정보석', '정보겸'}
# {value, value}
print(gajok)
print(type(gajok))  # <class 'set'>

# print(gajok[0])   TypeError: 'set' object is not subscriptable
# 인덱스(순서) 없음
print('정보석' in gajok)

# set 만들기
a = set('김보석')
print(a)
b = set(range(5))
print(b)
c = set()
print(c)
print(type([]))     # list  
print(type({}))     # dict

nums = [1,2,2,3,4,5,5,6,7,7,8]
print(set(nums))
print(list(set(nums)))
print(len(set(nums)))

# 집합연산
a = {1,2,3,4}
b = {3,4,5,6}
print(a|b)  # 합집합
print(a&b)  # 교집합
print(a-b)  # 차집합
print(b-a)  # 차집합
print(a^b)  # 대칭차집합 (한쪽에만 있는것)

# 부분집합
print( {1,2} <= a )
print( a >= {3,4} )
print( {5,6}.isdisjoint(a))     # 겹치는게 없는지 -> 없으면 True
print( {5,6}.isdisjoint(b))

# set 조작
a - {1,2,3}
a.add(4)
a.add(5)
print(a)
a.remove(3)
a.discard(4)
print(a)
# a.remove(20)   KeyError: 20
a.discard(10)   # 값이 없어도 에러 안 뜸
print(a)
# a.update(7)     TypeError: 'int' object is not iterable
a.update({7})
print(a)
a.update({8,9})
print(a)

for i in a:  #세트에 포함된 값  index:x
    print(i)

# 표현식
print({i for i in '김보석' if i not in '석'})   # 김 보 석

class_a = {'김유겸', '이현민', '박재영', '최민경'}
class_b = {'이현민', '최민경', '강인경'}

# a와 b 과목 다 들은 사람?
print( class_a & class_b )

# a만 들은 사람?
print( class_a - class_b )