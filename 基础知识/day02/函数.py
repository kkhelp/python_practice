"""
@Author: 匿名用户
@Date: 2026/12/3 16:13
@Desc: 
"""
import math
from decimal import Decimal

# def quadratic(a, b, c):
#     if not isinstance(a, (int, float)) or not isinstance(b, (int, float)) or not isinstance(c, (int, float)):
#         raise TypeError
#     # a = Decimal(str(a))
#     # b = Decimal(str(b))
#     # c = Decimal(str(c))
#     return (math.sqrt(b**2 - 4*a*c) - b) / (2*a), -((b + math.sqrt(b**2 - 4*a*c)) / (2*a))
#
# print('quadratic(2, 3, 1) =', quadratic(2, 3, 1))
# print('quadratic(1, 3, -4) =', quadratic(1, 3, -4))
#
# if quadratic(2, 3, 1) != (-0.5, -1.0):
#     print('测试失败')
# elif quadratic(1, 3, -4) != (1.0, -4.0):
#     print('测试失败')
# else:
#     print('测试成功')

# def test_rags(key, value = 0):
#     print(key, value)
#
# test_rags()

# list1 = [1, 2, 3, 3, 5]
# print(*list1) # 1 2 3 3 5

# def person(name, age, **kw):
#     print('name:', name, 'age:', age, 'other:', kw)
# dict1 = { "city": "BJ", "huji": "BJ" }
# person("张三", 18, **dict1)

# def person(name, age, *, city, job):
#     print(name, age, city, job)
# person("abc", 15, city="NJ", job="Engineer")

# def person(name, age, *args, city, job):
#     print(name, age, args, city, job)
# person("abc", 16,  city="JJ", job="P")
# person("abc", 15) # 抛异常，必须传入命名关键字参数

# def mul(x, y):
#     return x * y

def mul(*args):
    # if len(args) == 0 or args is None: return None
    if not args:
        raise TypeError("传参错误")
    b = 1
    for arg in args:
        b *= arg
    return b

# 测试
print('mul(5) =', mul(5))
print('mul(5, 6) =', mul(5, 6))
print('mul(5, 6, 7) =', mul(5, 6, 7))
print('mul(5, 6, 7, 9) =', mul(5, 6, 7, 9))
if mul(5) != 5:
    print('mul(5)测试失败!')
elif mul(5, 6) != 30:
    print('mul(5, 6)测试失败!')
elif mul(5, 6, 7) != 210:
    print('mul(5, 6, 7)测试失败!')
elif mul(5, 6, 7, 9) != 1890:
    print('mul(5, 6, 7, 9)测试失败!')
else:
    try:
        mul()
        print('mul()测试失败!')
    except TypeError:
        print('测试成功!')
