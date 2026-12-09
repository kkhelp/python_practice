"""
继承: 目的:复用父类的资源(属性+方法)
     实现: class 子类(父类类名):
     注意:
        1.只要在继承关系上 就可以复用父类的资源
        2.资源的查找规则 先在本类中找 本类没有再沿着继承关系逐级向上查询
        3.查看继承关系 ctrl+H
        4.单继承表示的是 is a的关系   Cat is a  Animal

Animal:
    name,age
    eat()
    sleep()

Dog:
Cat:
Monkey:
"""

class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print(f"{self.name} eats {self.age} times.")

    def sleep(self):
        print(f"{self.name} sleep")

class BigDog(Animal):
    def bigdog_run(self):
        print("大狗跑......")

class Dog(BigDog):
    def lookhome(self):
        print("小狗看家.....")

class Cat(Animal):
    def catchmouse(self):
        print("小猫抓老鼠.....")


d1=Dog("旺财",3)
d1.eat()
d1.sleep()
d1.bigdog_run()

d1.lookhome()



print("------------")
c1=Cat("橘猫",2)
c1.eat()
c1.sleep()
c1.catchmouse()


