"""
迭代器（Iterator）: 是Python中实现了**迭代器协议**的对象，
                 作用:它提供了一个统一的方式来逐个访问容器中的元素，而不需要了解容器的内部结构。

迭代器协议:
        __iter__():返回迭代器对象自身
        __next__():返回下一个元素，没有元素时抛出 `StopIteration`

可迭代对象: 实现了 `__iter__()` 方法的对象，该方法返回一个迭代器
Iterable:可迭代对象
Iterator:迭代器

语法糖: 写法简化 原理不变
内置方法代替__iter__,__next__()
    iter()
    next()

迭代器特点:
    1.惰性求值
    2.单向不可逆
    3.一次消费
    4.只存储当前元素和状态，不存储所有元素
"""
from collections.abc import Iterator


# todo 自定义迭代器实现列表倒序


class MyListReverse:
    def __init__(self,list1):
        self.list1 = list1
        self.index=len(list1)-1


    def __iter__(self):
        return self

    def __next__(self):
        v =  self.list1[self.index]

        if self.index < 0:
            raise StopIteration
        self.index -= 1

        return v



m1=MyListReverse([1,2,3,4,5])
print(isinstance(m1,Iterator))
print(next(m1))
print(next(m1))
print(next(m1))
print(next(m1))
print(next(m1))
print(next(m1))








