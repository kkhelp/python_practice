"""
方法重写:
    why: 父类方法无法满足子类需求
    how: 子类的方法名和父类的方法名一致
         ctrl+o 快速重写
    实例方法重写:复用父类的实例方法   super().父类实例方法名()
    类方法重写:复用父类的类方法    super().父类类方法名()    cls.__name__ 子类类名
                              父类类名.父类类方法名()    cls.__name__ 父类类名
    静态方法重写: 复用父类的静态方法  父类类名.父类静态方法名()

"""

''' 
# 实例方法重写
class Animal:
    def __init__(self, name):
        self.name = name

    def get_info(self):
        return f"名字:{self.name}"

class Dog(Animal):

    def __init__(self,name,age):
        super().__init__(name)
        self.age=age

    def get_info(self):
        # return f"名字:{self.name},年龄:{self.age}"
        message = super().get_info()
        return f"{message},年龄:{self.age}"


class Cat(Animal):
    def __init__(self,name,color):
        super().__init__(name)
        self.color=color

    def get_info(self):
        # return f"名字:{self.name},颜色:{self.color}"
        return f"{super().get_info()},颜色:{self.color}"


d1=Dog("旺财",5)
info1 = d1.get_info()
print(info1)
print("-----")
c1=Cat("橘猫","黄色")
info2=c1.get_info()
print(info2)
'''

# 类方法和静态方法重写

class Animal(object):

    @classmethod
    def drink(cls):
        print(f"classmethod  Animal is drink.",cls.__name__)


    @staticmethod
    def sleep():
        print(f"staticmethod  Animal is sleep.")

class Monkey(Animal):

    @classmethod
    def drink(cls):
        # super().drink()
        Animal.drink()
        print(f"classmethod  猴子 is drink.",cls.__name__)

    @staticmethod
    def sleep():
        # super().sleep()
        Animal.sleep()
        print(f"staticmethod 猴子 is sleep")

print("---------")
Monkey.drink()
print("---------")

Monkey.sleep()


