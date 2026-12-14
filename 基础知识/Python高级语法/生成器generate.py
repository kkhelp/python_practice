"""
@Author: 匿名用户
@Date: 2026/12/14 14:38
@Desc: 生成器generate

生成器：惰性求值，不预先计算所有值，只计算当前需要的值
    是 迭代器 同时也是 可迭代对象

简单示例：
def 生成器函数():
    yield 1
    yield 2
    yield 3
ls = 生成器函数()
for n in ls:
    print(n) # 1 2 3
使用next()获取生成器中的值
使用send()生成器发送值并获取值，比next()多出传值功能
send(None) 等同于 next()

close() 关闭生成器
"""
from collections.abc import Iterator, Iterable, Generator


# 演示使用函数创建生成器
# 所谓斐波那契数列就是从第3个数开始，等于前2个数之和。
def fib(n):
    a, b = 0, 1
    for i in range(n):
        yield a
        a, b = b, a + b
# f = fib(10)
# for n in f:
#     print(n)

# 累加，从 1~n
def sum_int(n):
    sum = 0
    for i in range(1, n + 1):
        sum += i
        yield sum
# s = sum_int(10)
# for n in s:
#     print(n)

# 求 n 的阶乘
def factorial(n):
    if n <= 0:
        raise ValueError("请传入一个正整数")
    res = 1
    for i in range(1, n + 1):
        res *= i
        yield res
# fa = factorial(5)
# for n in fa:
#     print(n)

def chuan_zhi():
    val = yield 1
    print(f"yield 1 val: {val}")
    val = yield 2
    print(f"yield 2 val: {val}")
    val = yield 3
    print(f"yield 3 val: {val}")
# cz = chuan_zhi()
# print(cz.send(None))
# print(cz.send(10))
# print(cz.send(20))
# print(cz.send(30))

# send 控制步长
def send_step(n):
    start = 1
    step = 1
    while True:
        val = yield start
        if val:
            step = val
        start += step
        if start > n:
            break
ss = send_step(100)
# for n in ss:
#     if n == 20:
#         ss.send(3)
#     if n == 80:
#         ss.close()
#     print(n)
# print(ss.send(None))
# print(ss.send(None))
# print(ss.send(None))
# print(ss.send(None))
# print(ss.send(2))
# print(ss.send(2))
# print(ss.send(2))
# print(ss.send(2))
# print(ss.send(10))
# ss.close()

ltl = [1, 2, 3]
print("可迭代对象", isinstance(ltl, Iterable))
print("可迭代对象", isinstance(ltl, Iterator))
print("可迭代对象", isinstance(ltl, Generator))
