"""
@Author: 匿名用户
@Date: 2026/12/12 10:19
@Desc: circle
"""
class RadiusError(Exception):
    pass

PI = 3.14

def is_radius_error(radius):
    if radius < 0:
        raise RadiusError("半径不能小于0")

def area(radius):
    is_radius_error(radius)
    return PI * (radius ** 2)

def perimeter(radius):
    is_radius_error(radius)
    return 2 * PI * radius
