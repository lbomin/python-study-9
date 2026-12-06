class Food:
    def __init__(self, name, price, stock=0):
        self.name = name
        self.price = price
        self.stock = stock

    def set_stock(self, stock):
        self.stock = stock


class FoodTruck:
    def __init__(self, name):
        self.name = name
        self.foods = []
        self.sales = 0

    # 음식 추가
    def add_food(self, food):
        self.foods.append(food)

    # 메뉴 보기
    def show_menu(self):
        print(f'\n===== {self.name} 메뉴 =====')

        for i, food in enumerate(self.foods, 1):
            print(f'{i}. {food.name} {food.price:,}원 / 재고: {food.stock}개')

    # 음식 선택 및 입력 검증
    def select_food(self):
        self.show_menu()

        while True:
            try:
                num = int(input('메뉴 번호: '))

                if 1 <= num <= len(self.foods):
                    return self.foods[num - 1]

                print('잘못된 메뉴 번호입니다.')

            except ValueError:
                print('숫자를 입력하세요.')

    # 주문하기
    def order(self):
        food = self.select_food()

        if food.stock > 0:
            food.stock -= 1
            self.sales += food.price

            print(f'{food.name} 주문 완료')
            print(f'남은 재고: {food.stock}개')
            print(f'현재 매출: {self.sales:,}원')

        else:
            print('품절입니다.')

    # 재고 관리
    def manage_stock(self):
        food = self.select_food()

        while True:
            try:
                amount = int(input('조정할 재고 수량: '))

                food.stock = max(0, food.stock + amount)

                print(f'{food.name} 현재 재고: {food.stock}개')
                break

            except ValueError:
                print('정수를 입력하세요.')

    # 영업 마감 및 정산
    def close_sales(self):
        waste_cost = 0

        for food in self.foods:
            waste_cost += food.stock * food.price * 0.3
            food.stock = 0

        profit = self.sales - waste_cost

        print('\n===== 영업 마감 =====')
        print(f'총매출액: {self.sales:,.0f}원')
        print(f'원가차감: {waste_cost:,.0f}원')
        print(f'최종수익: {profit:,.0f}원')
        print('영업을 종료합니다.')

    # 메인 프로그램
    def start_sales(self):
        while True:
            print(f'\n===== {self.name} =====')
            print('1. 메뉴보기')
            print('2. 주문하기')
            print('3. 재고관리')
            print('4. 마감하기')
            print('========================')

            num = input('기능 선택: ')

            if num == '1':
                self.show_menu()

            elif num == '2':
                self.order()

            elif num == '3':
                self.manage_stock()

            elif num == '4':
                self.close_sales()
                break

            else:
                print('잘못된 번호입니다.')


# 프로그램 실행
truck = FoodTruck('대박분식트럭')

gimbap = Food('김밥', 4000)
gimbap.set_stock(5)

truck.add_food(gimbap)
truck.add_food(Food('떡볶이', 6000, 5))
truck.add_food(Food('순대', 7000, 5))

truck.start_sales()