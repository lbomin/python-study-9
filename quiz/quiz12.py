# [파이썬 퀴즈12 - 회문 판별, N-gram]


# 문제1) 회문 판별
# 단어를 입력 받아서 회문(거꾸로 읽어도 같은 단어)인지 True / False 로 출력하세요.
# 예) level → True, hello → False
#a = str(input("텍스트 입력: "))
a = 'level'
# - 방법1 : 반복문으로 앞뒤 글자 비교
b = True
for i in range(len(a) // 2):
    if a[i] != a[-i-1]:
        b = False
        break
print('방법1: ',b)
# - 방법2 : 슬라이스로 뒤집어서 비교
print('방법2: ',a==a[::-1])


# +옵션) 문장 회문 : 공백과 대소문자를 무시하고 판별
# 예) 'Was it a car or a cat I saw' → True
a = a.replace(' ', '').lower()

print('옵션: ',a == a[::-1])

# 문제2) 2-gram
# 문자열 'Hello' 를 2글자씩 묶어 출력하세요.
# He
# el
# ll
# lo
a = 'Hello'
for i in range(len(a) - 1):
    print(a[i:i+2])

# 문제3) 단어 N-gram
# 문장과 숫자 n 을 입력 받아서 단어 단위 n-gram 을 출력하세요.
# 입력 예) this is python script / 3
# 출력 예)
# this is python
# is python script
# a = input("문장 입력: ").split()
# n = int(input("숫자 입력: "))
a = 'this is python script'.split()
n = 3

for i in range(len(a) - n + 1):
    print(' '.join(a[i:i+n]))

# 문제4) 파일에서 회문만 골라내기
# words.txt 파일에 단어를 한 줄에 하나씩 저장한 뒤
# 파일을 읽어서 회문인 단어만 출력하세요.

# words.txt 파일은 아래 코드를 실행하여 생성하세요.
with open('words.txt', 'w', encoding='utf-8') as f:
    f.write('apache\ndecal\ndid\nneep\nnoon\nrefer\nriver\n')
with open("words.txt", "r", encoding="utf-8") as f2:
    content = f2.read().split()

    for word in content:
        if word == word[::-1]:
            print(word)