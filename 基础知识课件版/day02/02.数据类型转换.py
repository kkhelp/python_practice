"""
@Author:志哥
@Date:2026/12/2 09:39
@Desc:数据类型转换
bool>int>float
自动类型转换:不需要额外操作 可以自动将一个数据类型的值转为另一个类型

强制类型转换:必须手动调用函数 才能使用将一个类型的值转为另一个类型




"""

print("------------------ 自动类型转换:不需要额外操作 可以自动将一个数据类型的值转为另一个类型 ----------------------")

num1=20
f1=3.14
b1=True # 1
print(type(num1),num1,type(f1),f1,type(b1),b1)
# int + float --> float
r1=num1+f1
print("r1 = ",r1,type(r1))
# int + bool ---> int
r2=num1+b1
print("r2 = ",r2,type(r2))

r3=num1+f1+b1
print("r3 = ",r3,type(r3))

# s1="Hello"
# print(s1+num1)

print("-----------------强制类型转换------------------")
print("------------将其他类型转为字符串 str()----------------")
num=10
f2=3.14
b2=True
r1=str(num)
print("r1 = ",r1,type(r1))
r2=str(f2)
print("r2 = ",r2,type(r2))
r3=str(b2)
print("r3 = ",r3,type(r3))

print("------------将其他类型转为整数 int()----------------")
print(int(3.14))
print(int(3.94))
print(int(True))
print(int("66"))
# print(int("66.13")) # ValueError: invalid literal for int() with base 10: '66.13'
# print(int("A")) # 整数纯数字

print("------------将其他类型转为小数 float()----------------")
print(float(3))
print(float(True)) # 1.0
print(float("9"))
print(float("9.9"))

print("------------将其他类型转为布尔 bool()----------------")

print(bool(9))
print(bool("安琪拉"))
print(bool("False"))
print(bool("")) # False
print(bool(3.14))


print("------------------其他----------------------")
# 执行字符串表达式
print(eval("2+3"))
print(eval("2*3"))

str1="Hello\nWorld"
print(str1)
print(repr(str1)) # 'Hello\nWorld'








