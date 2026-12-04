"""
@Author: 17932
@Date: 2026/12/1 14:25
@Desc: 我是文档字符串，用于描述本文档的作用
"""

var1, var2 = 10, 20
print(var1, var2) # 10 20
# 两数据交换 方式一
# var3 = var1
# var1 = var2
# var2 = var3
# 方式二
var1, var2 = var2,var1
print(var1, var2) # 20 10
# print("=====================")
# char1 = 10
# print(id(10))
# # print(id(char1) == id(var1)) # true
# # print(id(char1) == id(10)) # true
# # print(id(var1) == id(10)) # true
# # print(id(10) == id(10)) # true
print("=====================")
# 输入
a1 = input("请输入你的名字：")
print("你叫", a1)
