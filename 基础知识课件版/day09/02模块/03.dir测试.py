"""
@Author:志哥
@Date:2026/12/12 10:50
@Desc:
"""
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print("人吃饭")

    @classmethod
    def sleep(cls):
        print("人睡觉")


    @staticmethod
    def drink():
        print("人喝水")


print(dir(Person))

p1=Person("张三",20)

print(dir(p1))
# 当前模块内的资源
print(dir())
import  math
# 列出模块内的资源
print(dir(math))


