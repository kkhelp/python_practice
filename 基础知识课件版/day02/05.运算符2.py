"""
@Author:志哥
@Date:2026/12/2 11:30
@Desc:


逻辑运算符:
   and: 并且  x and y，若x为False返回x的值，否则返回y的值
   or: 或者   x or y，若x为True返回x的值，否则返回y的值
   not: 取反  若x为True返回False，若x为False返回True
"""

print("--------------逻辑运算符------------------")
print("--------------and--------x and y，若x为False返回x的值，否则返回y的值----------")
print("妲己" and '王昭君')

print(5 > 2 and 6 > 9)

print(5 > 9 and 10 > 9)
print("米莱迪" and 0)

print("--------------or-------x or y，若x为True返回x的值，否则返回y的值-----------")

print("妲己" or '王昭君')

print(6 > 9 or 10 > 9)
print(9 > 5 or 1 > 9)
print("--------------not ------------------")

print(not True)
print(not False)
print(not 3 > 2)
print(not "米莱迪")
print("-------------- if-else表达式 ------------------")
'''
 if-else表达式:
     v1 if 条件 else v2: 如果条件是True 返回 v1 否则返回 v2

'''
age = 1

r1 = "成年" if age >= 18 else "没有成年"
print(r1)

num1, num2 = 93, 66

# 获取较大值
maxnum = num1 if num1 > num2 else num2
print(maxnum)

print("较小值:", num1 if num1 < num2 else num2)

print("-------------- in 成员运算符 ------------------")
'''
in   a in b: 元素a 是否包含在 容器 b 中
not in: a not in b: 元素a 是否 不包含在 容器 b 中
'''

str1 = "Hello"
print("e" in str1)
print("安琪拉" in str1)
print("妲己" not in str1)
print("-------------- is 身份运算符 ------------------")
"""
a is b: 判断对象a的地址和对象b的地址是否一样
a is not b: 判断对象a的地址和对象b的地址是否不一样 不一样返回True
"""

str2 = "Hello"
str3 = "Hello"

str4 = "安琪拉"

print(id(str2), id(str3))
print(id(str2) == id(str3))
print(str2 is str3)

print("----")
print(str3 is str4)
print(str3 is not str4)

print("======")

str6 = "666"
str7 = str(666)

print(str6 == str7)
print(str6, id(str6))
print(str7, id(str7))
print(str6 is str7)
