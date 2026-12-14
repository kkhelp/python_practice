"""
@Author: 匿名用户
@Date: 2026/12/14 10:26
@Desc: python装饰器
对函数功能进行增强
自定义装饰器：
    def 装饰器名(callback):
        @functools.wraps(callback)
        def wrapper(*args, **kwargs):
            # 编写增强功能
            # 返回函数返回值
            return callback(*args, **kwargs)
        return wrapper

@functools.wraps(callback)
functools.wraps 会复制 __name__、__qualname__、__doc__、__dict__、__module__，
并设置 __wrapped__ 指向原函数。
几乎所有手写装饰器都应加它，否则调试、文档生成、框架反射都会出问题

使用自定义装饰器：
    方式一：
        被装饰函数名 = 装饰器名(被装饰函数名)
        被装饰函数名()
    方式二：
        @装饰器名
        def 被装饰函数名():
            pass

多层装饰器：
    @装饰器名1
    @装饰器名2
    def 被装饰函数名():
        pass
    执行顺序：装饰器1 -> 装饰器2 -> 被装饰函数
    装饰顺序：装饰器2 -> 装饰器1

带参数的装饰器：
    def 装饰器(参数列表):
        def inner(callback):
            def wrapper(*args, **kwargs):
                # 编写增强功能
                # 返回函数返回值
                return callback(*args, **kwargs)
            return wrapper
        return inner

类装饰器：
    class 类装饰器
"""
import functools
import time


# 定义一个计算函数执行时间的装饰器
def get_time_func(callback):
    # functools.wraps 会复制被装饰函数的属性
    # functools.wraps 会复制 __name__、__qualname__、__doc__、__dict__、__module__，
    # 并设置 __wrapped__ 指向原函数。
    # 几乎所有手写装饰器都应加它，否则调试、文档生成、框架反射都会出问题
    @functools.wraps(callback)
    def wrapper(*args, **kwargs):
        start = time.time()
        r = callback(*args, **kwargs)
        end = time.time()
        print(f"函数执行时间：{end - start}秒")
        return r
    return wrapper

@get_time_func
def add_int(*args):
    return sum(args)


# print(add_int(1, 2, 3, 4, 5))
# print(add_int.__name__, "获取函数名")

# 使用装饰器来包装类

def set_print(cls):
    # cls.__str__ = lambda self: f"测试装饰类__str__ {cls.__str__}"
    cls.__repr__ = lambda self: f"测试装饰类__repr__ {cls.__name__}"
    return cls

@set_print
class Test:
    pass

t1 = Test()
print(t1)




