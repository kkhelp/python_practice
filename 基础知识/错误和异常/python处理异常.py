"""
@Author: 匿名用户
@Date: 2026/12/11 16:06
@Desc: python处理异常
异常处理语法：
try:
    可能异常的代码块
except 异常类型:
    语句
except 异常类型 as e: # 将异常信息赋值给e
    语句
except (异常类型1, 异常类型2, ...): # 捕获多个异常
except: # 不写类型将捕获所有异常
    语句
else: # 没有异常时执行
    语句
finally: # 无论是否有异常，都会执行
    语句

所有异常的父类为 Exception，顶层根类为 BaseException
"""

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def __enter__(self): # 上下文管理器
#         return self
#     def __exit__(self, exc_type, exc_val, exc_tb): # 上下文管理器
#         print(exc_type, exc_val, exc_tb)
#
# with Person("小王", 18) as p:
#     print(p.name, p.age)

