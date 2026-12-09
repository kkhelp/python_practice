"""
@Author:志哥
@Date:2026/12/9 10:28
@Desc:
"""
class Person:
    country="China"
    # 限制实例属性的内容
    __slots__=['name','age','gender']

    def __init__(self, name, age,gender):
        self.name = name
        self.age = age
        self.gender = gender
        # self.height = height

    def eat(self):
        print(f"{self.name}爱吃 猪脚饭")


print(Person.country)

p1=Person("张三",20,'男')

p1.eat()
# print(p1.__dict__)

