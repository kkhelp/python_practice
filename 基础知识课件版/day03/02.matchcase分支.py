"""
分支:
    if分支:
    match case分支:


    match 表达式:
        case 常量值|常量值|常量值:
            分支内容
        case 常量值:
            分支内容
        ....
        [case _:
            分支内容]
    注意:
       1. case _ 是可以写也可以不写
       2. case _ 等同于if多分支中的else 当所有的case 都不满足时会执行
"""

num = 20


match num:
    case 1:
        print("壹")
    case 2:
        print("贰贰")

    case 3:
        print("叁叁叁")

    case _:
        print(f"您的数字{num}有误")

print("------------------------------------------")
'''
键盘输入星期几 判断是工作日还是休息日
'''
week = int(input("请您输入星期几:"))

match week:
    case 1 | 2 | 3 | 4 | 5:
        print("工作日")
    # case 2:
    #     print("工作日")
    #
    # case 3:
    #     print("工作日")
    # case 4:
    #     print("工作日")
    # case 5:
    #     print("工作日")

    case 6 | 7:
        print("休息日")

    # case 7:
    #     print("休息日")
    case _:
        print("你输入的星期有误")

print("---------------守卫模式-------------------------")
'''
<18 少年
<30 青年
<65 中年
>=65 老年
'''
age = int(input("请您输入年龄:"))#3
match age:
    case n1 if age < 18:
        print("少年", n1)
    case n2 if age < 30:
        print("青年", n2)
    case n3 if age < 65:
        print("中年", n3)
    case _:
        print("老年")
print("---------------守卫模式2-------------------------")

num = 30
match num:
    # 先将num的值赋值给x 再进行判断
    case x if x>20:
        print(x,"AAAA")





print("GameOver")
