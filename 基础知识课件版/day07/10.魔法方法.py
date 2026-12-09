"""

继承关系: object类是所有类的根父类 如果一个类没有显示继承另一个类 则此类是object的孩子
Animal Dog
       Cat
魔法方法: __方法名()__
        不需要手动调用 满足特定条件自动调用的方法

        __new__: 创建对象
        __init__: 对实例变量进行初始化
        __str__: 输出对象 会自动调用对象的__str__() 重写后 展示属性值
        __lt__: <
        __le__: <=
        __gt__: >
        __ge__: >=
        __eq__: equals
        __del__: 对象被回收前会调用

"""
'''
#继承关系的展示
class Animal:
    pass
class Dog(Animal):
    pass
'''



class Animal(object):

    def __new__(cls, *args, **kwargs):
        instance = super().__new__(cls)
        # print("__new__",id(instance))
        return instance

    def __init__(self, name, age):
        # print("__init__",id(self))
        self.name = name
        self.age = age

    def __str__(self):
        return f'名字:{self.name},年龄:{self.age}'

    def __lt__(self, other):
        return self.age < other.age

    def __eq__(self, other):
        return self.age == other.age and self.name == other.name


    def __del__(self):
        print("对象被回收了",self.name)

a1=Animal("旺财",3)

print(a1)
print(a1.__str__())
print("------")
a2=Animal("土狗",5)
print(a1 < a2)
print(a1 > a2)
print("------")

a3=Animal("斑点狗",3)
a4=Animal("斑点狗",3)
print(a3==a4)
print(a3 is a4)

