# [파이썬 퀴즈11 - 딕셔너리/세트]

# 문제1)
# 영어 문장을 입력 받아서 각 알파벳이 몇 번 나오는지 딕셔너리로 세고
# 많이 나온 순서대로 상위 3개를 출력하세요. (공백, 문장부호 제외 / 소문자로 통일)
print('문제 1')
#s = input('영어 문장 입력: ').lower()
s = 'a'
result = {}
for i in s:
    if i in 'abcdefghijklmnopqrstuvwxyz':
        result[i] = result.get(i, 0)+1
rank = sorted(result.items(), key=lambda x: x[1], reverse=True)        

for a, b in rank[:3]:
    print(a, b)
print('-'*50)


# 문제2)
maria = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
# - 평균 점수를 출력하세요.
# - 90점 이상인 과목만 딕셔너리 표현식으로 만들어 출력하세요.
print('문제 2')
print('평균:', sum(maria.values()) / len(maria))
result = {k: v for k, v in maria.items() if v >= 90}
print(result)
print('-'*50)

# 문제3)
# 두 사람의 관심사를 각각 콤마로 입력 받아서
# - 공통 관심사
# - 전체 관심사(중복 없이, 가나다 순 정렬)
# 를 출력하세요.
print('문제 3')
#a = input('첫 번째 사람: ').split(',')
#b = input('두 번째 사람: ').split(',')
a = set(i.strip() for i in '등산, 사진, 등산, 캠핑'.split(','))
b = set(i.strip() for i in '캠핑, 낚시, 사진, 캠핑'.split(','))
print('공통 관심사:', a & b)
print('전체 관심사:', sorted(a | b))
print('-'*50)

# 문제4)
# 간단한 영단어장
# words = {'apple': '사과', 'banana': '바나나', 'cherry': '체리'}
# 영단어를 입력하면 뜻을 출력하고, 없는 단어면 뜻을 입력 받아 단어장에 추가하세요.
# 'q' 입력 시 종료하고 전체 단어장을 출력합니다.
print('문제 4')
words = {'apple': '사과', 'banana': '바나나', 'cherry': '체리'}
while True:
    word = input('영단어 입력: ')

    if word == 'q':
        break

    if word in words:
        print(words[word])
    else:
        meaning = input('뜻 입력: ')
        words[word] = meaning
print(words)
print('-'*50)