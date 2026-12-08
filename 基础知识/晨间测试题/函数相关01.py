"""
@Author: 匿名用户
@Date: 2026/12/8 08:30
@Desc: 函数相关01
"""
from unittest import result

"""
0.参数的传递形式有哪几种? 使用时有什么注意点
    位置传参、关键字传参、默认值传参、可变长传参（*args 可变位长置传参  **kwargs 可变长关键字传参）
    解包传参：（集合没有顺序，不建议解包传参）
        解包元组 *tuple、解包列表 *list。如果是位置传参，需要序列元素顺序与参数循序对应上
        解包字典 **dict 字典key需要和传参名一一对应
    强制使用位置传参和关键字传参：
        / 的前面强制使用位置传参
        * 后面强制使用关键字传参
1.创建一个集合，包含数字 1 到 5 。再创建一个字典，键为集合中的数字，值为该数字的立方。

2.定义一个函数 cal，它接受两个整数参数 a 和 b，返回这两个数的商和余数，
  如果a 或 b 不是整数 直接返回 None
  并调用该函数计算 15和4的商和余数。如果b为0，则商和余数为 None

3.定义一个函数 greet，它接受一个字符串参数 name，并且有一个默认参数 message，默认值为 "Hello"，函数功能是打印出问候语，如 "Hello, Alice"。
  调用该函数时，分别传入和不传入 message 参数进行测试。

4.定义一个函数 find_all_even，它接受任意数量的整数参数，返回所有参数中的偶数。例如调用 find_all_even(1, 2, 3, 4, 5) 应返回 [2,4]。

"""
# 创建一个集合，包含数字 1 到 5 。再创建一个字典，键为集合中的数字，值为该数字的立方。
set1 = set((n for n in range(1, 6)))
dict1 = { n: n**3 for n in set1 }
# print(f"{set1=}, \n{dict1=}")
# print("分割线".center(42, "="))
# 定义一个函数 greet，它接受一个字符串参数 name，并且有一个默认参数 message，默认值为 "Hello"，
# 函数功能是打印出问候语，如 "Hello, Alice"。
#   调用该函数时，分别传入和不传入 message 参数进行测试。
def greet(name, message = "Hello"):
    print(f"{message} {name}")
# greet("Alice")
# greet("Alice", "Hi")
# print("分割线".center(42, "="))
# 定义一个函数 find_all_even，它接受任意数量的整数参数，返回所有参数中的偶数。
# 例如调用 find_all_even(1, 2, 3, 4, 5) 应返回 [2,4]。
def find_all_even(*args: int) -> list:
    if len(args) == 0: return []
    o_list = []
    for n in args:
        if n not in o_list and n % 2 == 0:
            o_list.append(n)
    return o_list
# print(find_all_even(1, 2, 3, 4, 5))
# print("分割线".center(42, "="))
# 定义一个函数 cal，它接受两个整数参数 a 和 b，返回这两个数的商和余数，
#   如果a 或 b 不是整数 直接返回 None
#   并调用该函数计算 15和4的商和余数。如果b为0，则商和余数为 None
def cal(a: int, b: int) -> int:
    if not isinstance(a, int) or not isinstance(b, int): return
    if b == 0: return
    return a // b, a % b
# print(cal(15, 4))

"""
斐波那契数列
1、1、1+1、1+(1+1),(1+1)*2+1,(1+1)*3+1*2,(1+1)*5+1*3,(1+1)*8+1*5,(1+1)*13+1*8
                   
"""
def fbnq_func(n: int) -> int:
    if n == 1 or n == 2: return 1
    return fbnq_func(n -1) + fbnq_func(n - 2)
# print(fbnq_func(15), "斐波那契数")
# 数学公式计算斐波那契数列
import math
def fbnq_gs(n: int) -> int:
    return (1 / math.sqrt(5)) * (((1+math.sqrt(5))/2)**n - ((1-math.sqrt(5))/2)**n)

# print(fbnq_gs(15), " 数学公式计算斐波那契数")
# print(math.sqrt(5))
"""
    1.获取 任意整数的阶乘

    2.猴子吃桃:
    有一堆桃子猴子第一天吃了其中的一半,并多吃了一个,猴子以后每天都吃其中一半,
    然后再多吃一个,第十天要吃桃子的时候发现只剩一个桃子(即还没有吃),请问之前一共有多少个桃子?1534
    n/2+1  n-(n/2+1)-> n/2-1 1/1 1
    (n/2-1)/2+1->n/4+1/2  n/2-1-n/4-1/2-> n/4-1-1/2 3/2 2+1
    (n/4-3/2)/2+1->n/8+1/4  n/4-3/2-n/8-1/4-> n/8-1-1/2-1/4 7/4 4+2+1
                                                                
    n 桃子数量 a 天数
    n/2**a - a/2**(a-1) 1/2**(a-1)+... = 1
                 /2**(a-1)
"""
def jc_int(arg: int) -> int:
    if arg == 1: return 1
    return arg * jc_int(arg - 1)
print(jc_int(5), "获取任意整数的阶乘")

jian = 0
for i in range(1, 10):
    # print(1/2**(i-1))
    jian += 2**(i-1)
print(jian)
def eat_t(a):
    jian = 0
    for i in range(1, a):
        jian += 2 ** (i - 1)
    # 2**a * 1 + jian
    print(2**a, "jian / 2 ** (a - 1)")
    print((jian / 2 ** (a - 1) + 1) * 2**a)
    # return 2**a * (1 + jian)
print(eat_t(9), "函数执行结果")
print("分割线".center(42, "="))
# def new_func1(n, i):
#     print(f"{n=},{i=}")
#     if n == 1: return n, i
#     n = n - (n / 2 + 1)
#     new_func1(n, i + 1)
# result = new_func1(1534, 1)
# print(result)
def new_func1(n, i):
    if i == 0: return n
    n = (n + 1) * 2
    return new_func1(n, i - 1)

print(new_func1(1, 9))






