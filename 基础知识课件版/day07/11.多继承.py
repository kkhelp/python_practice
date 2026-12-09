"""
继承: 目的:复用父类的资源(属性+方法)
     单继承: 实现: class 子类(父类类名):
     多继承: 实现: class 子类(父类类名1,父类类名2,...):
     注意:
        1.只要在继承关系上 就可以复用父类的资源
        2.资源的查找规则 先在本类中找 本类没有再沿着继承关系逐级向上查询
        3.查看继承关系 ctrl+H
        4.单继承表示的是 is a的关系   Cat is a  Animal
        5.多继承表示的是 has a的关系
           多继承的类 职责单一 维护一个独立的功能



"""


class Fly:
    def fly(self):
        print("fly")

class Run:
    def run(self):
        print("run")


class Swim:
    def swim(self):
        print("游泳....")


class Duck(Fly,Run,Swim):
    pass

class Bird(Fly,Run):
    pass

d1 = Duck()
d1.fly()
d1.swim()
d1.run()