"""
with:
    作用:提供了一种简洁的方式来确保资源的正确获取和释放
    语法: with 表达式 as variable:
    注意:
       1.表达式  满足上下文管理器协议
       2.通常是一个对象或函数调用，该对象需要是一个上下文管理器，即实现了 `__enter__`和`__exit__`方法
       3.variable：是可选的，用于存储expression的`__enter__`方法的返回值。


"""

''' 
try:
    # o = open(r"a.txt","w",encoding="utf-8")
    # o = open(r"a.txt","w",encoding="utf-8")
    with open(r"b.txt","w",encoding="utf-8") as o:
        o.write("CC")

except Exception as e:
    print("发生了异常")

finally:
    print(o.closed)
'''

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass




with Person("张三",20) as p:
    print(p)
    print(p.name)
    print(p.age)