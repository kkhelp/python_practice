"""
包: 作用:
       体系的是封装思想 封装的是相同功能的模块.py
    创建:
        1.使用pycharm 右键 新建 python软件包
        2.创建一个文件夹(目录) 手动创建一个__init__.py文件
    导入包中的资源:
       方式一: import 包
              python 不允许导入包中所有的资源 使用此种方式需要在__init__.py中指定导入本包哪个模块
              from . import 模块名
              from . import circle .:相对路径 当前位置
       方式二: import 包.模块 [as 别名]
              from 包 import 模块 [as 模块名]

       方式三:
            from 包名.模块名 import 资源名
       方式四:
          from 包 import *
           python 不允许导入包中所有的资源 使用此种方式需要在__init__.py中指定导入本包哪个模块
           __all__=['模块名']


"""

'''
# 方式一: import 包
import mygraphic

print(mygraphic.circle.PI)
print(mygraphic.circle.area(9))
print(mygraphic.rectangle.area(9,3))
'''

'''
方式二:
   1.import 包.模块 [as 别名]
import mygraphic.circle
import mygraphic.rectangle  as r

print(mygraphic.circle.PI)
print(mygraphic.circle.perimeter(9))

# print(mygraphic.rectangle.perimeter(9,3))

print(r.area(2,3))
'''
'''
方式二:
2.from 包 import 模块 [as 模块名]
from mygraphic import circle,rectangle as r

print("circle",circle.PI)
print("circle",circle.perimeter(9))

print("rectangle",r.perimeter(9,3))
print("rectangle",r.area(9,3))
'''

'''
方式三:导入包内指定模块中的资源
from mygraphic.circle import *
from mygraphic.circle import PI,area

print(PI)
print(area(9))
print(perimeter(9))
'''


'''
方式四:
          from 包 import *

'''

from mymath import *

print(basic_arithmetic.add(3,5))



