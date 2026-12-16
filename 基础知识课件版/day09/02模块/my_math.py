"""
    自定义模块
"""
def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    return a/b

def _remainder(a,b): # 为后面演示需要，故意以_开头
    return a%b



if __name__ == '__main__':
    print("__name__",__name__) # __main__

    print("my_math_add",add(1,2))


    print("my_math_divide",divide(10,4))
