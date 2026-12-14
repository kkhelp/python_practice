"""
@Author: 匿名用户
@Date: 2026/12/11 21:20
@Desc: main
模块导入：
    1. import 模块名
    2. from 模块名 import 方法名
    3. from 模块名 import * --> 导入模块所有非私有成员
    __all__ 指定 import * 可以导入哪些成员（定义在模块中）
        __all__ = [成员名1, 成员名2, ...]
导入的同名方法，写在后面的会方法会覆盖前面的

__name__ 检查模块是否为主模块
    __name__ == "__main__"
        True --> 主模块
        False --> 非主模块
    非主模块时，__name__ == 模块名

查看模块查找的顺序 sys.path

dir() 获取当前模块的成员列表
dir(模块) 获取指定模块的成员列表
dir(对象) 获取对象成员列表

"""
import sys

# import def_module_01 # 导入模块
# import def_module_02 # 导入模块
# from def_module_01 import add_num as _add # 给导入的方法起别名
# from def_module_02 import _str # 导入指定的方法
# from def_module_02 import * # 导入模块里的所有方法，不包括以 单下划线开头 的成员

# print(def_module_01.add_num(1, 2))
# print(_add(1, 2))
# print(_str(1, 2))
# print_num(1, 9)

# from def_module_01  import * # 使用__all__限制后，使用不可导入的成员会抛语法异常
# print(add_num(1,2))
# print(sub_num(1,2))

# 查看模块查找顺序
# print(sys.path)

# print(dir()) # 获取当前模块的成员列表
# ['__annotations__', '__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__spec__',
# 'def_module_02', 'sys']
# print(dir(def_module_02)) # 输出指定模块的成员列表
# ['__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__spec__',
# '_str', 'add_num', 'print_num']