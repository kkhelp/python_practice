"""
@Author: 匿名用户
@Date: 2026/12/7 11:20
@Desc: Python函数
"""
# def fun1(func):
#     print("fun1...")
#     # return "retuan fun1"
#     def fun2():
#         print("fun2...")
#         return "retuan fun2"
# @fun1
# def fun3():
#     print("fun3...")
#     return "retuan fun3"
# fun3()
import math
"""
1.定义一个打印矩形的函数接收两个参数 行,列 
   2 3 打印 2 行3列矩形 *****
   3 5 打印 3行 5列的矩形

2.定义一个函数 接收一个数 判断是否能被3整除 如果可以 返回 true 否则返回false 

3.定义一个函数 判断是否为质数 是 返回true  不是返回 false  
"""
def print_jx(n: int, m: int) -> None:
    for i in range(n):
        for j in range(m):
            print("*", end="")
        print()
# print_jx(2, 3)
# 定义一个函数 接收一个数 判断是否能被3整除 如果可以 返回 true 否则返回false
def is_san(num: int) -> bool:
    return num % 3 == 0
# print(is_san(10))
# 定义一个函数 判断是否为质数 是 返回true  不是返回 false
def is_zs(num: int) -> bool:
    if num == 2: return True
    if num % 2 == 0: return False
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0: return False
    return True
# print(is_zs(33))

# lst1 = ["a", "bbb", "ccc"]
# def change_lst1(str):
#     str = "aaa"
#     return str
# print(lst1)
# change_lst1(lst1[0])
# print(lst1)

"""
 (1) 获取任意个整数的和

 (1) 获取任意个整数的平均值

（3）定义一个函数calculate，功能可以接收2个整数，及其任意个运算符，实现对这2个整数的计算。
如果没有传入运算符，返回None
calculate(1,2) 返回None
calculate(1,2,"+") 返回3
calculate(1,2,"+","-","*","/"), 返回[3,-1,2,0.5]
如果做和除法相关操作时 除数为0 
calculate(1,0,"+","-","*","/","**"), 返回[1,1,"除数不能为0","除数不能为0",1]
"""
# 获取任意个整数的和
def sum_number(*nums):
    if len(nums) == 0: return 0
    return sum(nums)
# print(sum_number(1,2,3,96,74), " 获取任意个整数的和")

# 获取任意个整数的平均值
def get_average(*nums):
    if len(nums) == 0: return 0
    if len(nums) == 1: return nums[0]
    return sum(nums) / len(nums)
# print(get_average(5,69,8,4,12), " 获取任意个整数的平均值")

# 3）定义一个函数calculate，功能可以接收2个整数，及其任意个运算符，实现对这2个整数的计算。
# 如果没有传入运算符，返回None
def calculate(a, b, *opr):
    if len(opr) == 0: return
    result = []
    for op in opr:
        if (op == '/' or op == '%') and b == 0:
            result.append("除数不能为0")
        else:
            result.append(eval(f"a {op} b"))
    return result
# print(calculate(1,2))
# print(calculate(1,2,"+"))
# print(calculate(1,2,"+","-","*","/"))
# print(calculate(1,0,"+","-","*","/","**"))

# # 求一个整数n的阶乘！
# # （1）不使用递归
def factorial_value(n: int) -> int:
    if n <= 0: raise ValueError("请传入一个大于0的整数")
    if n == 1: return n
    fat = 1
    for i in range(1, n + 1):
        fat *= i
    return fat
# print(factorial_value(7), "不使用递归")
# 使用递归
def number_factorial(n: int) -> int:
    if n <= 0: raise ValueError("请传入一个大于0的整数")
    if n == 1: return 1
    return n * number_factorial(n - 1)
# print(number_factorial(7), "使用递归")


print("传参类型".center(30, "=") )
# 位置传参
def func1(a, b, c):
    print(f"{a=},{b=},{c=}")
# func1(1, "abc", 3.0) # a=1,b='abc',c=3.0
tuple1 = (4,5,6)
# func1(*tuple1)
lst1 = [7,8,9]
# 解包列表传参
# func1(*lst1)
# 解包字典传参，其中字典key需与函数参数名相同
dict1 = { "a": "zhangsan", "b": 18, "c": True }
func1(**dict1)
# 默认值传参
def func2(a, b = True):
    print(f"{a=},{b=}")
# func2(1) # a=1,b=True
# 关键字传参
def func3(a, b):
    print(f"{a=},{b=}")
# func3(a=12, b="你好") # a=12,b='你好'

# 可变长位置参数
def func4(*args, a):
    print(f"{args=},{a=}")
# func4(1,2,3, a=100) # args=(1, 2, 3)

# 可变长关键字参数
def func5(**kwargs):
    print(f"{kwargs}") # kwargs 是一个集合
# func5(a=1,b=2,c=3) # {'a': 1, 'b': 2, 'c': 3}
def func6(a, *args, **kwargs):
    print(f"{kwargs=},{a=},{args}")
# func6(3, 5, 100, b=1) # kwargs={'b': 1},a=3,(5, 100)

def add_book() -> None:
    pass