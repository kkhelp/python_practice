"""
@Author: 匿名用户
@Date: 2026/12/4 11:23
@Desc: 循环语句
for...in...循环
"""
# sum = 0
# for i in range(101):
#     sum += i if i % 2 == 0 else 0
#         # sum += i
# print(sum)

# 获取三位数的‘水仙花’数
# for i in range(100, 1000):
#     a, b, c = i % 10, i // 10 % 10, i // 100
#     if i == a**3 + b ** 3 + c**3:
#         print(f"{i} 是水仙花数")
    # print(i, a, b, c)

# 输出 1~200 内所有的数，
# 被3整除foo，被5整除baz，被7整除biz
# def get_suffix_words(num):
#     is_san, is_wu, is_qi = num % 3 == 0, num % 5 == 0, num % 7 == 0
#     suffix = str(num)
#     suffix += " foo" if is_san else ""
#     suffix += " baz" if is_wu else ""
#     suffix += " biz" if is_qi else ""
#     return suffix
# for i in range(1, 201):
#     # print(get_suffix_words(i))
#     print(str(i) + (" foo" if i%3==0 else "") + (" baz" if i%5==0 else "") + (" biz" if i%7==0 else ""))

"""
while循环
"""
# 1~100所有奇数的和
# i = 1
# sum = 0
# while i <= 100:
#     sum += i
#     i += 2
# print(f"1~100内所有奇数之和：{sum}")

# 获取1~100内所有能被3整除或者个位数是3的整数，5个一组输出
# i = 1
# step = 0
# while i <= 100:
#     if i % 3 == 0 or i % 10 == 3:
#         step += 1
#         print(i, end=" ")
#     if step % 5 == 0:
#         print()
#     i += 1


# 随机生成1~1000的数，不断的键盘输入，并给出提示，直到猜对
# from random import randint
# num = randint(1, 1000)
# while True:
#     i = int(input("请输入您猜的数字："))
#     # 您猜对了 猜大了 猜小了
#     tip_str = ""
#     if i == num:
#         print("666，您猜对了")
#         break
#     if i > num:
#         tip_str = "猜大了"
#     if i < num:
#         tip_str = "猜小了"
#     print(tip_str)

