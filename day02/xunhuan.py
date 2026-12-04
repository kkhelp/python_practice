"""
@Author: 17932
@Date: 2026/12/2 11:12
@Desc: 
"""

# list1 = list(range(100))
# t = 0
# for k in list1:
#     t += k
# print(t)
#
# # print(("安其拉"))
# print("")

# sum = 0
# for x in range(101):
#     sum = sum + x
# print(sum)
n = 100
while n >= 0:
    if n % 12 == 0:
        n -= 1
        continue # 跳出当前循环至下一循环
        # break 跳出循环
    print(n, end=" ")
    n -= 1
# L = ["张三", "李四", "王五"]
# for k in L:
#     print(f"you name is {k}")

