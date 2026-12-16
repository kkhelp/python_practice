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

"""
from collections.abc import Iterable, Iterator

print("----------判断是迭代器还是可迭代对象--------------")
l1 = [1, 2, 3, 4, 5]
# todo 列表是可迭代对象 不是迭代器
print("可迭代对象", isinstance(l1, Iterable))
print("迭代器", isinstance(l1, Iterator))

# 可迭代对象: 实现了 `__iter__()` 方法的对象，该方法返回一个迭代器
it1 = l1.__iter__()

print("迭代器判断", isinstance(it1, Iterator))

#todo 迭代器.__iter__() 返回迭代器自身
it2 = it1.__iter__()

it3 = it2.__iter__()
print("id(it1)", id(it1))
print("id(it2)", id(it2))
print("id(it3)", id(it3))

#todo 迭代器.__next__()

print("迭代器.__next__()",it3.__next__())
print("迭代器.__next__()",it3.__next__())
print("迭代器.__next__()",it3.__next__())
print("迭代器.__next__()",it3.__next__())
print("迭代器.__next__()",it3.__next__())


print("-------------------------------")


list2=[11,22,33,44,55,66,77,88,99]


it = list2.__iter__()

# print(it.__next__())
# print(it.__next__())
# print(it.__next__())
# print(it.__next__())
# print(it.__next__())
# print(it.__next__())
# print(it.__next__())
# print(it.__next__())
# print(it.__next__())
# print(it.__next__())

while True:
    try:
        print(it.__next__())
    except StopIteration:
        break

# for循环遍历容器 是 采用迭代器遍历的 语法糖
for i in list2:
    print(i)

