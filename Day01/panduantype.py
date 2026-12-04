"""
@Author: 17932
@Date: 2026/12/1 18:41
@Desc: 数据类型判断
"""
# str 是内置的类型名，用来充当变量后就无法使用str去作类型判断了
s = "张三"
num = 55
fl = 12.2
isTrue = True
print(type(s))
print(type(num))
print(type(fl))
print(type(isTrue))
print(isinstance(s, str))
print(isinstance(num, int))
print(isinstance(fl, float))
print(isinstance(isTrue, bool))