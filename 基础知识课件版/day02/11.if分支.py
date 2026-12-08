"""
@Author:志哥
@Date:2026/12/2 15:55
@Desc: 分支 条件选择

if分支三种形式:
    if单分支:
       if 布尔表达式:
             分支内容

    if双分支:
        if 布尔表达式:
            分支内容1
        else:
            分支内容2

        注意:
           1.如果是简单的if双分支 则可以使用 if else 表达式代替
           2.简单的if双分支:分支内容只有一行语句

    if多分支

"""


print("-----------------if单分支---------------------------")
age = 11
if age >= 18:
    print(f"{age}岁 已经成年了")


b1 = True



if b1:=False:
    print("哈哈哈")


if "米莱迪":
    print("嘿嘿嘿")




print("-----------------if双分支---------------------------")

age=20

# if age >=18:
#     print(f"{age}岁成年了")
# else:
#     print(f"{age}岁 还没有成年")

print(f"{age}成年" if age >=18 else f"{age}没有成年")







num1=20
num2=30


# if num1>num2:
#     print(f"{num1}大")
# else:
#     print(f"{num2}大")


print(f'{num1}大' if num1>num2 else f'{num2}大')


'''
判断一个年份是否为闰年:
1.能被400整除
2.能被4整除不能被100整除
'''

year =int(input("请您输入年份:"))

# if year %400==0 or year%4==0 and year%100!=0:
#     print(f'{year} 是闰年')
#
# else:
#     print(f'{year}不是闰年')


print(f"{year}是闰年" if year%400==0 or year%4==0 and year%100!=0 else f'{year} 平年')

print("GameOver")











