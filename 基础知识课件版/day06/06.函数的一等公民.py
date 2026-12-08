"""
在python中函数是一等公民
可以像普通值一样(数字 字符串 列表 ....) 赋值 传递 返回 存储到容器中
"""

v1=10

print("------------函数可以赋值给变量---------------")
def func1():
    print("HelloWorld")

print(type(func1),id(func1),func1)
# 函数可以赋值给变量
v2=func1

print(type(v2),id(v2),v2)

func1()
v2()

print("------------函数可以进行传递---------------")

def add(a,b):
    return a+b

# print(add(3,6))

def operator(m,n,func):
    return func(m,n) # func-->add(33,66)



result = operator(33,66,add)
print("result=",result)


print("------------函数可以作为返回值---------------")

def outer():
    print("outer")
    def inner():
        print("inner yyds")
        return "安琪拉"

    return inner


o=outer() # o inner 函数对象
print(o)

info = o()
print(info)


print("------------函数可以存储到容器内---------------")

def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    return a//b

#将函数对象存储到 列表内
funcs = [add,sub,mul,div]

for func in funcs:
    print(func(10,4),func.__name__)

