coffee = 10
money = 1000

while True :
    if money == 300:
        print("커피를 줍니다")
        coffee -= 1
        money -= 300

    elif money > 300 :
        print("거스름돈 %d를 주고 커피를 줍니다." % (money-300))
        money -= 300
        coffee -=1

    else :
        print("돈이 부족합니다. 커피를 줄 수 없습니다.")
        break

    print("남은 커피의 양은 %d개입니다." % coffee)

    if coffee == 0:
        print("커피가 다 떨어졌습니다. 판매를 중지하고 원두를 넣으세요")
        break
