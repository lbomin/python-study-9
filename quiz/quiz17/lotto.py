# - make_numbers(count=6) : 1~45 중 중복 없는 번호를 정렬해서 반환
# - check(my, win) : 맞은 개수 반환
# quiz16.py 에서 import 해서 5게임을 만들고 당첨 번호와 비교한 결과를 출력하세요.

import random

def make_numbers(count=6):
    return sorted(random.sample(range(1, 46), count))

def check(my, win):
    return len(set(my) & set(win))