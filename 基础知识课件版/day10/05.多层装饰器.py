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
多层装饰器: 一个函数想要装饰多个功能
   装饰顺序: 由内向外
   执行顺序: 由外向内

"""
import time

# todo 时间装饰器

def time_decorator(func):
    # print("-----time_decorator---")
    def time_inner(*args, **kwargs):
        start = time.time()
        print(f"时间装饰器开始执行:{start},函数名是:{func.__name__}") #log_inner
        v = func(*args, **kwargs)
        end = time.time()
        print(f"时间装饰器即将结束执行:{end},耗时:{end - start:.2f},函数名是:{func.__name__}")
        return v
    return time_inner



# todo 日志装饰器
def log_decorator(func):
    # print("-----log_decorator---")
    def log_inner(*args, **kwargs):
        print(f"日志装饰器开始执行:参数是:{args,kwargs},函数名是:{func.__name__}") #add
        v = func(*args, **kwargs)
        print(f"日志装饰器即将结束:参数是:{args,kwargs},结果是:{v},函数名是:{func.__name__}")
        return v
    return log_inner

@time_decorator
@log_decorator
def add(a,b,c):
    print("add 执行了......")
    time.sleep(3)
    return a+b+c
'''

add---> add
        log
        time

'''

# print(add.__name__)


# result = add(3,6,9)
#
# print("result:", result)
'''

v = time_decorator(log_decorator(add))

print(v(1, 2, 3))
'''