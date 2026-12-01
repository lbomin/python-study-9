# 재귀함수

# 함수 안에서 자기 자신(함수)을 다시 호출하는 구조

# 함수() 함수() 함수() ... 함수()(return 필수)

# 무한루프 (호출)
# def hello():
#     print('Hello')
#     hello()

# hello()

def hello(count):

    if count == 0:
        return
    print('hello', count)
    count -= 1
    hello(count)

hello(5)


def countdown(n):
    if n == 0:
        print('발사')
        return
    print(n)
    countdown(n-1)

countdown(3)


# 팩토리얼  5!  5*4*3*2*1   10! 10*9*8...2*1

# 반복문
# 재귀함수

def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n-1)

print(factorial(5))

# 반복
def factorial2(n):
    resilt = 1
    for i in range(1, n+1):
        resilt = resilt * i

    return resilt

print(factorial2(5))

# 리스트의 합계 재귀함수
def sum_list(nums):
    if not nums:    # 빈 리스트
        return 0
    return nums[0] + sum_list(nums[1:])

print(sum_list([1,2,3,4,5]))