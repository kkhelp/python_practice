"""
@Author:志哥
@Date:2026/12/1 16:02
python是动态类型语言; 数据类型随着值的类型变化而变化
判断数据的类型:
   type(数值|变量)
   isinstance(对象,类型): 判断对象是否属于此类型



数据类型的分类:
    数值类型:
         整数:
         小数:
         布尔:

整数类型 int:
   1.数字中间可以添加下划线 提高数据的可读性
   2.小整数池 [-5,256]
   3.常量折叠: 如果在非交互环境下 如果有多个相同的 整数值且不在小整数池范围内 只会开辟一块内存空间

小数类型 float:
   1.浮点类型是一个约数(大概的数)
   2.想要表示精确的小数 使用 Decimal
"""

f1=0.1
print(type(f1),f1)

f2=3.14E3
print(type(f2),f2)


print(0.1+0.2) # 0.30000000000000004


from keyword import kwlist

from decimal import Decimal

d1=Decimal('0.1')
d2=Decimal('0.2')
print(d1+d2) # 0.3

