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

布尔类型 bool:
  1.表示真假对错  True:真 对  False:假 错
  2.True: 1
    False: 0
  3.bool类型 其实是int类型的孩子
  4.表示False的值:
        0 0.0 None '' "" False 空的容器

"""
b1=True
b2=False
print("b1 = ",b1,"b2 = ",b2)
print(type(b1))# bool
print("--------")
print(6+True)
print(6+False)
print(isinstance(True,bool))
print(isinstance(True,int))

print("----------------------")

# if 3>2:
# if 3:
# if -3:
# if 3.14:
# if '安琪拉':
# if False:
# if 0:
# if 0.0:
# if None:
# if "":
if '':
    print("HelloWorld")


print("GameOver")

bool


