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


list1 = [i for i in range(21) if i %2==0]
for e in list1:
    if e==8:
        break





# todo 生成指定数量个偶数



class MyEvenIterator:
    def __init__(self, endcount):
        #偶数的起始值
        self.start=0
        #一共产生几个偶数
        self.endcount=endcount
        #记录产生的偶数数量
        self.count=0

    def __iter__(self):
        return self

    def __next__(self):
        v=self.start

        self.count+=1
        if self.count>self.endcount:
            raise StopIteration
        self.start+=2
        return v




m1=MyEvenIterator(11)
# print(next(m1))
# print(next(m1))
# print(next(m1))
# print(next(m1))
# print(next(m1))
# print(next(m1))

while True:

    try:
       num = next(m1)
       if num==8:
           break
    except StopIteration:
        break

# for e in m1:
#     if e==8:
#         break
#     print(e)
