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

带参数的装饰器 可以使用装饰器传递数据
   注意: 带参数的装饰器 进行装饰后 会执行两层函数 最终返回的是最内部的函数对象

类装饰器:



"""

def log_level(meessage):
    # print("log_level 执行了")
    def log_decorator(func):
        # print("log_decorator 执行了")
        def inner(*agrs,**kwagrs):
            print(f"日志的级别是:{meessage} ,参数是:{agrs,kwagrs} ")
            v = func(*agrs,**kwagrs)
            print(f"日志的级别是:{meessage} ,参数是:{agrs,kwagrs} ,结果是:{v}")

            return v

        return inner
    return log_decorator



@log_level("ERROR")
def sub(a,b):
    return a-b


# print(sub.__name__)

# result = sub(12,3)
# print("result =",result)