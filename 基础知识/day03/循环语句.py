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

# for n in range(10):
#     # 执行break跳出循环之后，else将不执行
#     if n == 3: break
#     print(n, end=" ")
# else:
#     print("else语句执行了")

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

"""
嵌套循环
"""
# for i in range(3):
#     for j in range(5):
#         print("*", end="")
#     print()

# for i in range(6):
#     for j in range(i + 1):
#         print("*", end="")
#     print()

# tlen = 4
# for i in range(5):
#     for j in range(4 - i):
#         print(" ", end="")
#     for j in range(8):
#         print("*", end="")
#     # tlen -= 1
#     print()

# 打印九九乘法表
# for i in range(1, 10):
#     for j in range(1, i + 1):
#         print(f"{j}*{i}={i*j:<4}", end="")
#     print()

# 打印菱形图案 6格
# for i in range(6):
#     for j in range(6 - i):
#         print(" ", end="")
#     for j in range(i):
#         print("*", end=" ")
#     print()
# for i in range(6):
#     for j in range(i):
#         print(" ", end="")
#     for j in range(6 - i):
#         print("*", end=" ")
#     print()

# for i in range(6, 0, -1):
#     print(i)

# 1 3 5 7 9  1 2 3 4 5
# 0 1 2 3 4  1 3 5 7 9
# 打印空心菱形
# tep = 1
# for i in range(5):
#     for a in range(5 - i):
#         print("*", end="")
#     for b in range(tep):
#         print(" ", end="")
#     tep += 2
#     for c in range(5 - i):
#         print("*", end="")
#     print()
# tep = 7
# for i in range(4):
#     for a in range(i + 2):
#         print("*", end="")
#     for b in range(tep):
#         print(" ", end="")
#     tep -= 2
#     for c in range(i + 2):
#         print("*", end="")
#     print()

"""
for else循环
for循环正常结束会执行else中语句
break跳出for循环后，else中的语句不执行
"""
# 判断一个数是否是质数(大于1的自然数，只有1和本身的约数)
# z_num = int(input("请输入一个数："))
# for i in range(2, (z_num // 2) + 1): # 或者z_num开平方
#     # for j in range(2, i):
#     if z_num % i == 0:
#         print(f"{z_num} 不是质数")
#         break
# else: # 循环整除结束(没有触发break)才会执行
#     print(f"{z_num} 是质数")
