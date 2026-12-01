# 파일 입출력

# 파일에 작성하기
# 읽기/쓰기
#  'r' 'w'

# open(파일명, 모드, encoding)   utf-8
# 읽기 'r'  쓰기 'w'    추가이어쓰기 'a'

# 현재 이 파이썬을 슬행하는 위치결로가 기준 경로가 됨
file1 = open('hello.txt', 'w', encoding='utf-8')
file1.write('김보석')
file1.write(' 바보')
file1.write(' 소추')
file1.close()   # 파일 닫기

file2 = open('hello.txt', 'r', encoding='utf-8')
s2 = file2.read()
print(s2)
file2.close()

# with 문 -> 해당 블록 실행문이 띁나면 자동으로 close 까지 해줌
with open('hello.txt', 'r', encoding='utf-8') as file3:
    print(file3.read())

with open('hello2.txt', 'w', encoding='utf-8') as file4:
    for i in range(5):
        file4.write(f'보현이도 {i} \n')

lines = ['바보\n', '소추\n', '울보\n']
with open('hello2.txt', 'w', encoding='utf-8') as file4:
    file4.writelines(lines)

    # append 추가하다, 이어쓰다
with open('hello2.txt', 'a', encoding='utf-8') as file4:
    file4.write('정보현도 바보 소추\n')

with open('hello2.txt', 'r', encoding='utf-8') as file4:
    line = file4.readline() # 한줄씩 읽어오기
    print(line)
    while line != '':
        print(line)
        line = file4.readline()

with open('hello2.txt', 'r', encoding='utf-8') as file4:
    for line in file4:      # 한줄씩 읽어오기
        print(line, end='')
        
with open('hello2.txt', 'r', encoding='utf-8') as file4:
    lines = file4.readlines()
    print(lines)


### csv 확장자 형태 파일로 저장

scores = [['김진형', 90, 95], ['공진형', 80, 85]]
with open('scores.csv', 'w', encoding='utf-8') as file5:
    file5.write('이름,국어,영어\n')
    for score in scores:
        file5.write(f'{score[0]},{score[1]},{score[2]}\n')

with open('scores.csv', 'r', encoding='utf-8') as file5:
    header = file5.readline()
    for line in file5:
        print( line.split(','))        

#readlines() -> 리스트
# '\n' replace('\n','') strip('\n')

