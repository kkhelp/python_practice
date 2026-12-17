"""
@Author: 匿名用户
@Date: 2026/12/5 11:36
@Desc: custom_defs
"""
from random import randint
# 获取指定长度的随机数值类型元素的列表
def get_random_numbers(start = 0, stop = 100, length = 10):
    if not isinstance(length, int) or not isinstance(start, int) or not isinstance(stop, int):
        raise TypeError
    if start >= stop: raise ValueError("取值范围异常")
    if length <= 0: raise ValueError("传参 length 应该大于 0")
    return [randint(1, 100) for n in range(length)]

