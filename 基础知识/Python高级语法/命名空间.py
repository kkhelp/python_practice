"""
@Author: 匿名用户
@Date: 2026/12/14 08:22
@Desc: 命名空间
一般命名空间分三层：
    1.内置命名空间：解释器全局唯一
        python解释器启动时创建，不会删除
    2.全局命名空间
        当前模块的全局变量和函数
    3.局部命名空间
        函数内部定义的变量和函数

global关键字：用以修改全局作用域的变量
    可变类型：不指定也能修改全局变量
    不可变类型：不指定不能修改全局变量
nonlocal关键字：修改外层作用域的变量
类作用域不参与global和nonlocal的查找链
"""
# from 基础知识.Others.算术运算符 import var4

var1 = "abc"
var2 = [1, 2, 3]

def func2():
    # global var4 # 声明未定义的var4
    # print(var4) # 直接使用报错
    # 隐晦的创建了全局变量var4
    # global var4
    # var4 = 100
    var1 = "def"
    print(var1, "func2 var1打印")
    def func3():
        # print(var1, "func3 使用global之前打印") # 报错：var1未定义
        # global var1 # 指向全局变量var1 "abc"
        nonlocal var1 # 指向外层的var1 "def"
        # var1 = "ghi"
        print(var1, "func3 使用global之后打印")
    func3()
func2()
# print("函数func2中利用global声明的var4", var4)

def func1():
    # var2.append(5) # 函数内没有定义var2，使用的是上一层的var2
    # global var2 # 将函数内部的var2指向全局的var2
    # var2 = var2 + [6]
    # 使用global，函数内使用var1，指向的是全局变量的var1
    # global var1
    # 不使用global，修改var1时，var1只能识别成函数内部的局部变量
    # nonlocal var1 # 必须指向函数体内的变量 SyntaxError: no binding for nonlocal 'var1' found
    var1 = "def"
    pass

# func1()
# print(var1, var2)

