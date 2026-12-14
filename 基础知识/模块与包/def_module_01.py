"""
@Author: 匿名用户
@Date: 2026/12/11 21:18
@Desc: def_module_01
"""
# import * 导入模块时，只允许导入__all__中的成员
# __all__ = ["add_num"]

def add_num(a, b):
    return a + b

def sub_num(a, b):
    return a - b

def mul_num(a, b):
    return a * b

def div_num(a, b):
    if b == 0:
        raise ZeroDivisionError("除数不能为0")
    return a / b