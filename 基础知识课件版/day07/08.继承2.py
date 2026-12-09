"""
继承: 目的:复用父类的资源(属性+方法)
     实现: class 子类(父类类名):
     注意:
        1.只要在继承关系上 就可以复用父类的资源
        2.资源的查找规则 先在本类中找 本类没有再沿着继承关系逐级向上查询
        3.查看继承关系 ctrl+H
        4.单继承表示的是 is a的关系   Cat is a  Animal
"""
class Animal:
    num=20
    def __init__(self,name):
        self.name=name
    def eat(self):
        print(f"{self.name} eats")
    @classmethod
    def drink(cls):
        print("Animal drink")

    @staticmethod
    def speak():
        print("Animal speak")
class Dog(Animal):
    def __init__(self,name,age):
        # self.name=name
        super().__init__(name)
        self.age=age
        self.name="中华田园犬"

    def show(self):
        print(f"{self.name} show {self.age} ")

print(Dog.num)
Dog.drink()
Dog.speak()
print("----------")
d1=Dog("旺财",3)
d1.eat()
d1.show()
print(d1.__dict__)