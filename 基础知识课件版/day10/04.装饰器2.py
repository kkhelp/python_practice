"""
装饰器: 作用: 在不修改函数的前提下 完成对函数的功能增强
语法结构: 本质是闭包
        1.有函数嵌套 外层函数接收要装饰的函数对象
        2.有内部函数使用外部函数变量
        3.外部函数返回内部函数对象
        def outer(func):
           def inner(*agrs,**args):
               函数调用前 功能增强
               v=func(*agrs,**args)
               函数调用后 功能增强
               return v
           return inner

开闭原则:
    开:对功能的拓展是开放的
    闭:对原码的修改是关闭的
装饰器的使用:
    1.将被装饰的函数作为参数传递给装饰器
    2.简化使用
      在要装饰的函数上@装饰器名
"""

#日志装饰器 展示执行函数的参数 以及返回值

def log_decorator(func):
    def inner(*args, **kwargs):
        print(f"前 函数名:{func.__name__},参数:{args,kwargs}")
        v=func(*args, **kwargs)
        print(f"后 函数名:{func.__name__},参数:{args, kwargs},结果是:{v}")
        return v

    return inner


@log_decorator
def add(a,b):
    return a+b


r1 = add(3,9)
print("r1",r1)

print("---------------")

@log_decorator
def mul(a,b,c):
    return a*b*c


r2 = mul(3,6,2)
print("r2",r2)
