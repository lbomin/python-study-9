# [파이썬 퀴즈16 - 클래스]


# 문제1) 두 점 사이의 거리 구하기
# x, y 좌표를 속성으로 가지는 Point2D 클래스를 만들고
# 두 점 사이의 거리를 구하는 메서드 distance(other) 를 만드세요.
# p1 = Point2D(30, 20), p2 = Point2D(60, 50) → 42.42...
# (피타고라스 정리 : sqrt(a² + b²), math.sqrt 사용)
import math

class Point2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self, other):
        return math.sqrt((other.x - self.x)**2 + (other.y - self.y)**2)

p1 = Point2D(30, 20)
p2 = Point2D(60, 50)

print(p1.distance(p2))

# 문제2) 학생 성적 관리
# Student 클래스
# - 속성 : name, scores(딕셔너리 {'국어': 90, ...})
# - 메서드 : total(), average(), grade()  (평균 90 이상 A, 80 이상 B, 70 이상 C, 나머지 F)
# 학생 3명을 만들어 이름, 평균, 학점을 출력하세요.
class Student:
    def __init__(self, name, scores):
        self.name = name
        self.scores = scores

    def total(self):
        sum1 = 0
        for i in self.scores.values():
            sum1 += i
        return sum1
    
    def average(self):
        avg = self.total() / len(self.scores)
        return avg

    def grade(self):
        avg = 0
        avg = self.average()
        if avg >= 90:
            return 'A'
        elif avg >= 80:
            return 'B'
        elif avg >= 70:
            return 'C'
        else: 
            return 'F'
        
s1 = Student('김철수', {'국어': 90, '영어': 85, '수학': 95})
s2 = Student('이영희', {'국어': 80, '영어': 75, '수학': 85})
s3 = Student('박민수', {'국어': 70, '영어': 65, '수학': 75})

students = [s1, s2, s3]

for s in students:
    print(f'{s.name}: 평균 {s.average()}점, 학점 {s.grade()}')



# 문제3) 상속
# Animal 클래스 (속성 name, 메서드 speak() → '...')
# Dog, Cat 클래스가 Animal 을 상속받아 speak() 를 오버라이딩 하세요.
# Dog → '멍멍', Cat → '야옹'
# 리스트에 여러 동물을 넣고 반복문으로 '이름: 울음소리' 를 출력하세요.
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print('...')

class Dog(Animal):
    def speak(self):
        return '멍멍'

class Cat(Animal):
    def speak(self):
        return '야옹'

animals = [Dog('초코'), Cat('나비'), Dog('몽실'), Cat('냥이')]
for a in animals:
    print(f'{a.name}: {a.speak()}')