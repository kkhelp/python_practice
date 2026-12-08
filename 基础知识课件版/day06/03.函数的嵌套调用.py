"""
函数的嵌套调用:
    函数内 调用函数
"""



def func1():
    print("杨幂yyds A")
    print("杨幂yyds A")
    func2()
    print("杨幂yyds C")
    print("杨幂yyds C")




def func2():
    print("坤坤 打篮球 yyds A")
    print("坤坤 打篮球 yyds A")

    print("坤坤 打篮球 yyds C")
    print("坤坤 打篮球 yyds C")


func1()


def func3():
    print("AAAA")
    def func4():
        print("BBBB")

    func4()


func3()


