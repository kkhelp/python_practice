"""
@Author: 17932
@Date: 2026/12/2 10:11
@Desc: 类型转换
"""
# print(bool(-23))
# str1 = "agsdh"
# print(list(str1))
# print(tuple(str1))
# print(bool(None))
# print(eval("12//5"))
# print(str1.split(","))

# x = -9
# if x >= 2:
#     print(f"第一个判断：{x}")
# elif x >=-2:
#     print(f"第二个判断：{x}")
# else:
#     print(x)

# 先将 5 % 2 的结果赋值给 i，然后在进行比较判断。
# 一定要加括号将海象运算符包裹起来，因为其优先级较低
# if (i := 5 % 2) > 0:
#     print(i)

# a = 10
# b = "123"
# 不能自动转换数据类型的，不能直接进行比较
# print(a > b)
# 字符串逐个根据ASCII码比较，比较出结果就直接返回，不会在继续向后比较
# print('Ac' > 'acqw')

# l = [1,2,3,4,5]
# print(1 in l) # True
# print(1 not in l) # False

# a = 10
# b = 'add'
# c = 10
# # 比较地址而不是值
# print(a is b) # False
# print(a is c) # True

# name = "张三"
# age = 18
# # 常用的格式化输出写法
# # 是由 str.format()简化而来
# # 双花括号会对花括号转义，使其失去格式化作用
# print(f"你的名字是{{name}},今年{age}岁了") # 你的名字是{name},今年18岁了
#
# if 1 < 2:
#     print("分支语句")
# else:
#     print("不会执行")

# list1 = [1, 2, 3]
# list1.append(6)
# print(list1)

words = ["apple", "banana", "avocado", "blueberry", "cherry"]
groups = {}
for w in words:
    groups.setdefault(w[0], []).append(w)
print(groups)