# a = 3
# b = 7

# print(a > b)
# print(a <= b)
# print(a == b)
# print(a != b)

# num = input("정수입력 >> ")
# answer = "홀수" if (int(num) % 2) == 1 else "짝수"
# print(f"{num}는(은) {answer}입니다.")

# money = int(input())
# if money >= 10000:
#     print("택시를 탄다")

# money = int(input())
# if money >= 10000:
#     print("택시를 탄다")

# money = 11000
# if money >= 10000:
#     print("택시를 탄다")
# else:
#     print("버스를 탄다")

# money = 9000
# if money >= 10000:
#     print("택시를 탄다")
# else:
#     print("버스를 탄다")

num = int(input()) #15
if (int(num) % 3) and (int(num) % 5) == 0: # 0(False) and True -> False
    print("3과 5의 배수입니다")
else:
    print("3과 5의 배수가 아닙니다")