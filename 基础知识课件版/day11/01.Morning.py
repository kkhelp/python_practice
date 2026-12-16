"""
0. 装饰器 迭代器  的作用 如何判断一个对象是生成器 还是迭代器 还是可迭代对象

   global nonlocal的作用

1. 创建一个迭代器类MyIterator，用于获取从0开始到指定值之间所有的偶数

2. 使用生成器生成指定数量个斐波那契数 并测试


3.定义一个装饰器 添加后 执行函数 所有的字母都是大写
        def hello():
            从小写字母中随机获取5个值 拼接为字符串
            return 字符串

        使用装饰器 将函数调用后的内容 字母转为大写

"""
from collections.abc import Iterable, Iterator, Generator

l1 = [1, 2, 3]

it = l1.__iter__()

g1 = (i for i in range(5))

print(isinstance(g1, Iterable))
print(isinstance(g1, Iterator))
print(isinstance(g1, Generator))

print("----------------")

'''
1. 创建一个迭代器类MyIterator，用于获取从0开始到指定值之间所有的偶数
   10   0 2 4 6 8 10
   20
    
'''


class MyIterator:
    def __init__(self, endnum):
        self.endnum = endnum
        self.start = 0

    def __iter__(self):
        return self

    def __next__(self):
        v = self.start
        if self.start > self.endnum:
            raise StopIteration

        self.start += 2

        return v


m1 = MyIterator(10)

for e in m1:
    print(e)

# print(m1)
# print(next(m1))
# print(next(m1))
# print(next(m1))
# print(next(m1))
# print(m1.__next__())
# print(m1.__next__())
# print(m1.__next__())
# l1 = [i for i in range(11) if i %2==0]
#
# for e in l1:
#     if e==6:
#         break
# while True:
#     try:
#         n = next(m1)
#         if n==6:
#             break
#     except StopIteration:
#         break

'''
2. 使用生成器生成指定数量个斐波那契数 并测试
   0 1 1 2 3 5 8 13 .....
'''
print("--------------------------------------")


def get_fb(end_count):
    a = 0
    b = 1
    count = 0
    while count < end_count:
        yield a
        count += 1
        a, b = b, a + b


g = get_fb(5)
# print(g.__next__())
# print(next(g))
for e in g:
    print(e)

print("-------------------")

'''
3.定义一个装饰器 添加后 执行函数 所有的字母都是大写
        def hello():
            从小写字母中随机获取5个值 拼接为字符串
            return 字符串

        使用装饰器 将函数调用后的内容 字母转为大写
'''

import string
import random


def upper_decorator(func):

    def inner(*args, **kwargs):
        #函数调用前 功能增强
        v = func(*args, **kwargs)
        #函数调用后 功能增强
        v=v.upper()

        return v
    return inner


@upper_decorator
def hello():
    # 1.从小写字母中随机获取5个值
    l = string.ascii_lowercase
    info = random.choices(l, k=5)

    # 2.拼接为字符串
    str2 = "".join(info)
    # 3.返回字符串
    return str2


print(hello())
print(hello())
