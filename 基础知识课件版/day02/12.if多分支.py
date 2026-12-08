"""
@Author:志哥
@Date:2026/12/2 16:32
@Desc:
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
        if 布尔表达式1:
             分支内容1
        elif 布尔表达式2:
            分支内容2
        elif 布尔表达式3:
            分支内容3
        ....
        [else:
            分支内容n
        ]
    注意:
       1.else 是可以写也可以不写
       2.else 当所有的if都不满足时执行

"""

'''
根据x的值获取y的值
x>=2   y=3x

-2<=x<2  y=5x+3

x<-2:   y=-6x+2

'''

x = -6
#
# if x>=2:
#     print(3*x)
# elif -2 <= x < 2:
#     print(5*x+3)
# elif x<-2:
#     print(-6*x+2)

if x >= 2:
    print(3 * x)
elif -2 <= x < 2:
    print(5 * x + 3)

else:
    print(-6 * x + 2)

print("GameOver")
