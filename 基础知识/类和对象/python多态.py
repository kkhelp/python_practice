"""
@Author: 匿名用户
@Date: 2026/12/9 16:19
@Desc: python多态
多态：
    同一个方法，不同的实现
"""
class Animal:
    def speak(self):
        print("Animal")
class Dog(Animal):
    def speak(self):
        print("Dog")
class Cat(Animal):
    def speak(self):
        print("Cat")
class Naa(Dog, Cat):
    def speak(self):
        print("Naa")
def print_cla_name(cls):
    cls.speak()

a1 = Animal()
d1 = Dog()
c1 = Cat()
n1 = Naa()

print_cla_name(a1) # Animal
print_cla_name(d1) # Dog
print_cla_name(c1) # Cat
print_cla_name(n1) # Naa
