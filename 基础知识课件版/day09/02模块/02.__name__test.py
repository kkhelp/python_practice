'''
__name__:内置属性 区分 当前模块是否作为主模块执行
        如果作为主模块执行 值是 __main__
        如果作为导入模块执行 值是 模块名

模块的查找顺序:  sys.path
'''

import my_math
import sys

def print_hello(count):
    for i in range(count):
        print("杨幂yyds",i+1)


if __name__ == '__main__':

    print_hello(3)

    print("test__name__",my_math.add(3,9))
    print("test__name__",my_math.divide(20,5))
    print("----------------")
    print(sys.path)
    sys.path.append(r"D:/a")
    for e in sys.path:
        print(e)

    import  a
    a.abc()
