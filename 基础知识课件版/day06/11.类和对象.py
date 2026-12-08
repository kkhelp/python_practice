"""
类: 对一类事务共有特征的描述 模版|图纸
    属性: 状态信息
    方法: 动作信息
对象: 具体的实例

人的类:
    属性: name age height
        实例属性: 每一个对象独有的
        类属性: 所有对象共享的
    方法: eat() sleep()

声明类:
    class 类名:  大驼峰  XxxYyyZzz
        属性:
            实例属性
            类属性
        方法
            实例方法
            类方法
            静态方法

创建对象:
对象名=类名(实例属性值)
"""

class Person:
    """
    人的类
    """
    #类属性
    country="China"

    def __init__(self,name,age,height):
        self.name = name
        self.age = age
        self.height = height

    def eat(self):
        print(f"{self.name}吃 隆江猪脚饭....")


    def sleep(self):
        print(f"{self.name}正在睡觉....")

    @staticmethod #静态方法
    def show():
        print("Person staticmethod  show()")

    @classmethod #类方法
    def drink(cls):
        print("Person drink.....")

# print(Person.__dict__)
# 对象名=类名(实例属性值)
p1=Person("张三",20,1.78)
print(p1.name,p1.age,p1.height)
print(p1.__dict__)

p2=Person("李四",30,1.79)
print(p2.__dict__)