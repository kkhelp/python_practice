"""
@Author: 匿名用户
@Date: 2026/12/4 18:41
@Desc: 函数
def 函数名称(参数列表):
    函数体
    [return {表达式]]
"""
# 定义个两数相加函数
def num_add(a, b):
    """
    计算两数相加并返回结果(我是函数的说明文档)
    :param a:
    :param b:
    :return:
    """
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("参数a, b类型错误，要求int")
    return a + b
# print(num_add(5, 6))

# 函数可以没有 return 返回值，默认返回None
def not_return():
    print("我没有return")
# print(not_return()) # None

# 使用 return 可以提前结束函数

"""
1.定义一个打印矩形的函数接收两个参数 行,列 
   2 3 打印 2 行3列矩形 *****
   3 5 打印 3行 5列的矩形

2.定义一个函数 接收一个数 判断是否能被3整除 如果可以 返回 true 否则返回false 

3.定义一个函数 判断是否为质数 是 返回true  不是返回 false  
"""
def print_symbol(row, col, sym = "*"):
    """
    打印矩形的函数接收两个参数 行,列
    :param row: 行
    :param col: 列
    :param sym: 指定打印符号
    :return:
    """
    for r in range(row):
        for c in range(col):
            print(f"{sym}", end="")
        print()
# print_symbol(3, 5)
def is_aliquot(dividend, divisor = 3):
    if dividend < divisor: return False
    return dividend % divisor == 0
# print(is_aliquot(6))
import math
def is_primes(num):
    """
    判断一个数是否为质数
    :param num:
    :return: bool
    """
    if num < 2: return False
    if num == 2 or num == 3: return True
    # 质数一定是奇数
    for n in range(3, int(math.sqrt(num)) + 1, 2):
        if num % n == 0: return False
    return True
# print(is_primes(12))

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
def integer_sum(*args):
    """
    获取任意个整数的和
    :param args:
    :return:
    """
    # 整数校验
    if len(args) == 0: return 0
    sum = 0
    for n in args:
        if not isinstance(n, int): raise TypeError
        sum += n
    return sum
# print(integer_sum(10,20,8))
print(integer_sum.__annotations__)

def number_average(*args):
    if len(args) == 0: return 0
    sum = integer_sum(*args)
    # avg = sum / len(args)
    return sum / len(args)
# print(number_average(22,58,6,9))
# from decimal import Decimal
# n1 = Decimal(str(1.3))
# print(n1)

def calculate(n1, n2, *oper):
    if len(oper) == 0: return
    if not isinstance(n1, int) or not isinstance(n2, int):
        raise TypeError
    lst = []
    for op in oper:
        if (op == "/" or op == "%") and n2 == 0:
            lst.append("除数不能为0")
            continue
        lst.append(eval(f'n1 {op} n2'))
        # match op:
        #     case '+':
        #         lst.append(n1 + n2)
        #     case '-':
        #         lst.append(n1 - n2)
        #     case '*':
        #         lst.append(n1 * n2)
        #     case '/':
        #         lst.append("除数不能为0" if n2 == 0 else n1 / n2)
        #     case '**':
        #         lst.append(n1 ** n2)
    return lst
# print(calculate(1,0, "%", "/", "*"))
# x1, x2 = 2, 5
# op = '**'
# print(eval(f'x1 {op} x2'))

# 求一个整数n的阶乘！
# 不使用递归
def calculate_factorial(n):
    if not isinstance(n, int):
        raise TypeError
    if n <= 1: return 1
    cal = 1
    for i in range(2, n + 1):
        cal *= i
    return cal
# print(calculate_factorial(5))

# 使用递归
def compute_recursive_factorial(n):
    if not isinstance(n, int):
        raise TypeError
    if n <= 1: return 1
    return n * compute_recursive_factorial(n - 1)

# print(compute_recursive_factorial(5))

"""
匿名函数
lambda 参数列表: 表达式
"""

