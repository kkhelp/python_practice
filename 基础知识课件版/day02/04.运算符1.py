"""
@Author:志哥
@Date:2026/12/2 11:12
@Desc:
算数运算符:
    +
    -
    *
    /
    //:整除 不保留小数
    %: 取模 (获取余数)
       判断是否整除 余数为0是整除
       1 2 3 打鱼  4 5  筛网
       6 7 8 打鱼  9 10 筛网
    **:
"""
print("------------------算数运算符-------------------")
print(3 + 3)
print(9 - 8)
print(3 * 5)
print(10 / 4)  # 保留小数
print(10 // 4)
print(10 % 4)
print(2 ** 4)  # 2^4
print(3 ** 2)
print(9 ** 0.5)
print("------------赋值运算符------------")
'''
赋值运算符:
=
+=
-=
*=
/=
%=

:= 赋值比较操作 
'''
num = 20
print(num)
num += 30  # num=num+30
print(num)

num2 = 90

num2 -= 60  # num2=num2-60
print(num2)

num3 = 10

num3 %= 3  # num3=num3%3
print(num3)

if (num4 := 10) > 9:

    print(num4)
    print("Hello")

print("GameOver")
print("------------比较运算符------------")
'''
>
<
>=
<=
!=
==
'''
print(9>6) # True
print(9<6) # F
print(9>=6)# T
print(9<=6)#F
print(9==6)#F
print(9!=6)#T
print(9>=9)

print("安琪拉">"米莱迪")

# 字符串中的数据  从前向后逐个按照编码值比较
print("ADC">"AP")

print("Z">"A")




