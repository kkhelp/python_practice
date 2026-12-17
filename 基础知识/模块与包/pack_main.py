"""
@Author: 匿名用户
@Date: 2026/12/12 10:09
@Desc: pack_main
导入包：
    1. import 包名
    2. import 包名.模块名
    3. from 包名 import 模块名
    4. from 包名.模块名 import 成员名
    5. from 包名.模块名 import *
    6. from 包名 import *


"""

"""
import sys

# 通过 包.模块名 导入包中的模块
# 不在包中的__init__导入对应模块也能使用
import mymath.advance_calculate as adcalculate

# 会导入__init__.py 中的导入的包
# 如果__init__中不导入任何模块，将不能通过 包.模块名 的方式访问包中的模块
import mymath
from 基础知识.模块与包 import mygraphic

print(sys.path)

print(adcalculate.my_power(5, 9))

print(mymath.basic_arithmetic.add(6,12))
# print(my_power(2, 3))

# mygraphic 包中指定了__all__之后，以下方式都可以直接导入指定了的模块
# from mygraphic import *
from mygraphic import circle, rectangle
# 不管包的__init__文件中有没有导入模块，都可以通过 from 包.模块名 import 资源名 的形式访问模块中的资源
from mygraphic.circle import area as circle_area
print(circle.area(3))
print(rectangle.perimeter(10, 15))
print(circle_area(10))
"""
# from mymath import *

# print(advance_calculate.my_power(5, 9))