"""
闭包:
    作用: 延长变量的生命周期(保存变量的状态)
    语法实现:
        1.有函数嵌套
        2.有内部函数使用外部函数变量
        3.外部函数返回内部函数对象

    注意:
       1.如果内部函数使用了外部函数的变量 则变量会存到内部函数对象 __closure__ 中
       2.__closure__ 是一个元组

"""


def outer():
    num = 20
    num2=90

    def inner():
        print("num = ", num)
        print("num2 = ", num2)

    return inner

in1 = outer()

# in1()

# c1 = in1.__closure__
# print(c1)

for c in in1.__closure__:
    print(c,c.cell_contents)


