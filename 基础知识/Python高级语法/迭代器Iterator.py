"""
@Author: 匿名用户
@Date: 2026/12/14 09:55
@Desc: 迭代器Iterator
迭代器：iterator
    迭代器是一个对象，对象实现了__iter__()和__next__()方法

迭代器的特点：
    惰性求值：需要时才计算下一个值，不预先计算所有值
    单向不可逆：迭代器不能被逆向访问
    一次性消费：迭代器对象只能被使用一次
    只存储当前元素和状态，不存储所有元素

可迭代对象：iterable
    可重复消费

"""
#
class MyIterator:
    def __init__(self, lst = None):
        self.lst = list(lst) if lst else []
        self.idx = -1

    def __iter__(self):
        # self.idx = -1
        # return iter(self.lst) # 返回新的迭代器，不必实现__next__
        return self # 返回self，必须实现__next__
    def __next__(self):
        self.idx += 1
        if self.idx >= len(self.lst):
            raise StopIteration # 使用异常 StopIteration 结束迭代
        return self.lst[self.idx]

# m = MyIterator([1, 2, 3])
# for n in m:
#     print(n, type(n))
# print("===========================")
# for n in m:
#     print(n)

# d = [1, 2, 3, ["a", "b"]]
# f = list(d) # 浅拷贝
# d[3].append("c") # 修改d中的可变类型，f跟着变了
# print(f)

# 列表倒叙
class MyReverse:
    def __init__(self, lst):
        self.lst = lst
        self.idx = 1
    def __iter__(self):
        return self
    def __next__(self):
        l = len(self.lst) - self.idx
        self.idx += 1
        if l < 0:
            raise StopIteration
        return self.lst[l]
# mr = MyReverse([1, 2, 3, 4, 5])
# for n in mr:
#     print(n)

# 定义迭代器获取指定[1,n]范围内的奇数
class MyJiShu:
    def __init__(self, n):
        self.n = n
        self.idx = 1
    def __iter__(self):
        return self
    def __next__(self):
        val = self.idx
        self.idx += 2
        if val >= self.n:
            raise StopIteration
        # self.idx += 2
        return val
# j_s = MyJiShu(10)
# for n in j_s:
#     print(n)

# 获取 n 个斐波那契数列
class Fiber:
    def __init__(self, num):
        self.num = num
        self.a = 1
        self.b = 1
    def __iter__(self):
        return self
    def __next__(self):
        if self.num <= 0:
            raise StopIteration
        val = self.a
        self.num -= 1
        self.a, self.b = self.b, self.a + self.b
        return val

f = Fiber(10)
for n in f:
    print(n)
