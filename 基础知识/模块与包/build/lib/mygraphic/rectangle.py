"""
@Author: 匿名用户
@Date: 2026/12/12 10:21
@Desc: rectangle
"""
def is_value_error(width, height):
    if width < 0 or height < 0:
        raise ValueError("宽高不能小于0")

def area(width, height):
    is_value_error(width, height)
    return width * height

def perimeter(width, height):
    is_value_error(width, height)
    return 2 * (width + height)