"""
global: 声明变量是全局的
nonlocal: 非局部 声明变量是嵌套的

注意:
   1.模块  类 函数 会产生独立的作用域
"""


a=10
print(f"全局 a的值是:{a}")

def func1():
    #声明变量a 是全局的a
    global a

    a=100
    print(f"func1 a的值是:{a}")

func1()
print(f"全局 a的值是:{a}")

print("----------------------------------")

b=33

print("1全局的b ",b)
def func1():
    b=333
    print("2 嵌套func1 b ",b)

    def func2():
        # 声明时嵌套作用域的b
        nonlocal b
        # global b
        b=666
        print("3局部 func2 b ",b)
    func2()
    print("4嵌套 func1 b ", b)


func1()
print("5全局的b ",b)
#33 333 666 333 33

print("-----------------可变类型-----------------")

list1=[1,2,3,4]


print("全局上",list1)
def func2():
    list1.append(5)
    print("局部", list1)

func2()
print("全局下",list1)




