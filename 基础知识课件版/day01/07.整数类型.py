"""
@Author:志哥
@Date:2026/12/1 15:43
@Desc:

python是动态类型语言; 数据类型随着值的类型变化而变化
判断数据的类型:
   type(数值|变量)
   isinstance(对象,类型): 判断对象是否属于此类型



数据类型的分类:
    数值类型:
         整数:
         小数:
         布尔:

整数类型:
   1.数字中间可以添加下划线 提高数据的可读性
   2.小整数池 [-5,256]
   3.常量折叠: 如果在非交互环境下 如果有多个相同的 整数值且不在小整数池范围内 只会开辟一块内存空间
"""

print("----------动态类型展示------------")
num=33
print(num)

num='张三'
print(num)

print("----------整数类型------------")

num1=30
print(num1)
print("类型",type(num1)) # int

print(isinstance(num1,int)) # True
print(isinstance(666,int)) # True



num2=111_1111_1111
print(num2)


print("--------小整数池-----------")
num3=19
num4=19
print(num3==num4)
#todo id(对象) 可以获取对象的内存地址
print(id(num3))
print(id(num4))
print(id(num3)==id(num4))

print("--------常量折叠-----------")

num6=900
num7=900
print(num6==num7)
print(id(num6))
print(id(num7))
print(id(num6)==id(num7))




