"""
@Author: 匿名用户
@Date: 2026/12/15 08:30
@Desc: test002
"""
import functools
import string
from collections.abc import Generator, Iterator, Iterable

"""
0. 装饰器 迭代器  的作用 如何判断一个对象是生成器 还是迭代器 还是可迭代对象
    装饰器：增强被装饰函数的功能
        函数装饰器、类装饰器、
    生成器：惰性求值
    迭代器：获取迭代对象中的元素
        是一种特殊的迭代器，是迭代器的简写
        使用yield关键字定义；
        使用yield关键字返回一个值，终止程序执行，保存状态；
        使用next()函数获取下一个值，如果没有值则返回StopIteration异常
        使用send()向生成器发送值，send(None)等同于next()
        value = yield 1 使用send(值) 值会被value接收，
        初始需要先next()或send(None)获取下一个值，才能使用send(值)进行传值
        yield from
        遇到return会终止生成器，并将return后的内容当成异常信息抛出
    迭代器：逐个获取迭代对象中的元素
        只存储一个元素和当前状态、只能被消费一次、
    isinstance(lst, Generator) 判断是否生成器
    isinstance(lst, Iterator) 判断是否迭代器
    isinstance(lst, Iterable) 判断是否可迭代对象
   global nonlocal的作用：
   global 变量：可以在局部（嵌套）作用域中改变全局变量的引用
   nonlocal 变量：可以在局部（嵌套）作用域中改变上一层的变量的引用

1. 创建一个迭代器类MyIterator，用于获取从0开始到指定值之间所有的偶数

2. 使用生成器生成指定数量个斐波那契数 并测试



3.定义一个装饰器 添加后 执行函数 所有的字母都是大写
        def hello():
            从小写字母中随机获取5个值 拼接为字符串
            return 字符串

        使用装饰器 将函数调用后的内容 字母转为大写
"""
# lst = []
# isinstance(lst, Generator)

# 创建一个迭代器类MyIterator，用于获取从0开始到指定值之间所有的偶数
class MyIterator:
    def __init__(self, end = 1):
        self.start = 0
        self.end = end
    def __iter__(self):
        return self
    def __next__(self):
        if self.end <= 0: raise ValueError("end must be greater than 0")
        if self.start > self.end: raise StopIteration
        val = self.start
        self.start += 2
        return val

# mi = MyIterator(10)
# for n in mi:
#     print(n)

# 使用生成器生成指定数量个斐波那契数 并测试

def fib(n):
    a, b = 0, 1
    for i in range(n):
        yield a
        a, b = b, a+b
# t = fib(5)
# for x in t:
#     print(x)

# 定义一个装饰器 添加后 执行函数 所有的字母都是大写
#         def hello():
#             从小写字母中随机获取5个值 拼接为字符串
#             return 字符串
#
#         使用装饰器 将函数调用后的内容 字母转为大写
s1 = "sagasg"
s1.upper()
import random
def upper_str(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        res = func(*args, **kwargs)
        return res.upper()
    return wrapper

@upper_str
def hello():
    xs = string.ascii_lowercase
    return "".join(random.choices(xs, k = 5))

# print(hello())

