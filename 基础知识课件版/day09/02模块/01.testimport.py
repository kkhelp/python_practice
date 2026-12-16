"""
模块: 一个py结尾的文件就是一个模块
     模块内可以有 变量 常量 类  函数..
导入模块:
    方式一:  import 模块名 [as 别名]
            模块名|别名.资源名
    方式二: from 模块名 import 资源名1 [as 别名1],资源名2 [as 别名2]
        1.如果有同名的资源 可以通过添加别名的方式进行区分
        2.同名资源 谁距离使用者近谁生效

    方式三: from 模块名 import *
        情形一: 默认不能导入私有的资源 资源名前有_
        情形二: 可以在模块内指定 __all__=['资源名'...] 指定暴露的资源 含私有资源
"""

''' 
#  方式一:  import 模块名 [as 别名]
import my_math

print(my_math.add(3,3))
print(my_math.multiply(3,6))
print(my_math._remainder(10,3))

import my_shape as m

m.print_rectangle(3,2)
m.print_diamond(9)
'''

'''
# 方式二: from 模块名 import 资源名



from my_math import  add,subtract,multiply as m1
from my_shape import print_diamond,multiply as m2
print("add",add(3,6))
print("subtract",subtract(9,6))
print("multiply",m1(4,6))
m2("安琪拉",3)

'''
'''
from my_math import *

print("add",add(3,6))
print("subtract",subtract(3,6))
print("multiply",multiply(3,6))
print("divide",divide(3,6))
print("_remainder",_remainder(3,6))
'''

from my_math2 import *

print("add",add(3,6))
print("multiply",multiply(5,6))
print("_remainder",_remainder(10,6))
# print("subtract",subtract(10,6))





