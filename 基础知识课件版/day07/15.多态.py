"""
多态:同一个行为 不同对象 有不同的展示形式
python:是鸭子多态

没有类型约束
只看对象是否有同名的方法
约定
"""

'''
class Animal:
    def eat(self):
        print("动物吃饭")


class Monkey(Animal):
    def eat(self):
        print("猴子爱吃桃子")

class Dog(Animal):
    def eat(self):
        print("小狗爱吃骨头")

class Cat(Animal):
    def eat(self):
        print("小猫爱吃鱼.....")
'''



class Monkey:
    def eat(self):
        print("猴子爱吃桃子")

class Dog:
    def eat(self):
        print("小狗爱吃骨头")

class Cat:
    def eat(self):
        print("小猫爱吃鱼.....")

class Rabbit:
    def eat(self):
        print("兔子爱吃胡萝卜.....")
'''
强类型的语言: a必须是Animal或者Animal的孩子
def show_eat(Animal a):
    animal.eat()
'''

# 可以展示不同对象的吃饭内容
def show_eat(a):
    a.eat()

m1=Monkey()
d1=Dog()
c1=Cat()
r1=Rabbit()

show_eat(m1)
show_eat(d1)
show_eat(c1)
show_eat(r1)


