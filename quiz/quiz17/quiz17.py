# [파이썬 퀴즈16 - 예외 처리 / 모듈]


# 문제1)
# 두 숫자와 연산자(+, -, *, /)를 입력 받아서 계산 결과를 출력하는 계산기를 만드세요.
# - 숫자가 아닌 값을 입력하면 '숫자를 입력하세요'
# - 0으로 나누면 '0으로 나눌 수 없습니다'
# - 지원하지 않는 연산자면 직접 ValueError 를 발생시켜 '지원하지 않는 연산자' 출력
# 'q' 를 입력할 때까지 반복합니다.
# 입력 예) 10 / 3
while True:
    text = input('계산식 입력: ')

    if text == 'q':
        print('종료')
        break

    try:
        a, op, b = text.split()

        a = float(a)
        b = float(b)

        if op == '+':
            c = a + b
        elif op == '-':
            c = a - b
        elif op == '*':
            c = a * b
        elif op == '/':
            c = a / b
        else:
            raise ValueError('지원하지 않는 연산자')

        print(c)

    except ZeroDivisionError:
        print('0으로 나눌 수 없습니다')

    except ValueError as e:
        if str(e) == '지원하지 않는 연산자':
            print(e)
        else:
            print('숫자를 입력하세요')


# 문제2)
# quiz16 폴더에 lotto.py 모듈을 만들고
# - make_numbers(count=6) : 1~45 중 중복 없는 번호를 정렬해서 반환
# - check(my, win) : 맞은 개수 반환
# quiz16.py 에서 import 해서 5게임을 만들고 당첨 번호와 비교한 결과를 출력하세요.

import lotto
import random

balance = int(input('초기 가상 예치금: '))
initial = balance

total_rounds = 0
total_games = 0
total_cost = 0
total_prize = 0

rank_count = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}

try:
    while balance >= 1000:
        print(f'\n현재 잔액: {balance:,}원')
        text = input('구매할 게임 수 (종료: q): ')

        if text == 'q':
            break

        try:
            count = int(text)
            cost = count * 1000

            if count <= 0:
                print('1게임 이상 입력하세요.')
                continue

            if cost > balance:
                print('예치금이 부족합니다.')
                continue

            total_rounds += 1

            win = lotto.make_numbers()

            # 보너스 번호 생성
            bonus = random.choice(
                [n for n in range(1, 46) if n not in win]
            )

            print('당첨 번호:', win)
            print('보너스 번호:', bonus)

            for i in range(count):

                my = lotto.make_numbers()
                result = lotto.check(my, win)

                rank = 0

                if result == 6:
                    status = '1등 당첨'
                    prize = 2000000000
                    rank = 1

                elif result == 5 and bonus in my:
                    status = '2등 당첨'
                    prize = 50000000
                    rank = 2

                elif result == 5:
                    status = '3등 당첨'
                    prize = 1500000
                    rank = 3

                elif result == 4:
                    status = '4등 당첨'
                    prize = 50000
                    rank = 4

                elif result == 3:
                    status = '5등 당첨'
                    prize = 5000
                    rank = 5

                else:
                    status = '낙첨'
                    prize = 0

                # 개별 게임 비용 및 당첨금 정산
                balance += prize - 1000
                total_games += 1
                total_cost += 1000
                total_prize += prize

                if rank != 0:
                    rank_count[rank] += 1

                # print(f'{i+1}게임: {my} / '
                #       f'{result}개 일치 / {status}')

        except ValueError:
            print('숫자를 입력하세요.')

except KeyboardInterrupt:
    print('\n사용자 요청으로 시뮬레이션 중단')

# 최종 정산
print('\n===== 최종 정산 =====')
print(f'초기 예치금: {initial:,}원')
print(f'누적 구매 회차: {total_rounds:,}회')
print(f'누적 구매 게임: {total_games:,}게임')
print(f'누적 구매 금액: {total_cost:,}원')
print(f'누적 당첨금: {total_prize:,}원')
print(f'최종 잔액: {balance:,}원')
print(f'순손익: {balance - initial:,}원')

refund = total_prize / total_cost * 100 if total_cost else 0
print(f'환급률: {refund:.2f}%')

print('\n===== 당첨 통계 =====')

for rank, count in rank_count.items():
    print(f'{rank}등 당첨 횟수: {count:,}회')

print(f'낙첨 횟수: {total_games - sum(rank_count.values()):,}회')