"""
方法:
    实例方法: 使用实例资源(属性+方法)
           1.第一个参数是self 调用方法的对象
           2.通过对象调用
    类方法: 不需要使用实例资源会 使用类资源
           1.装饰器@classmethod
           2.第一个参数是 cls 类本身  cls.__name__ 类的名字
           3.通过类名进行调用

    静态方法: 不使用实例资源 也不使用类资源 定义一个独立的逻辑
          1.装饰器 @staticmethod
          2.通过类名进行调用


"""

class Cat:
    country="中华田园"
    def __init__(self, name, color):
        self.name = name
        self.color = color


    def eat(self):
        print(f"{self.name} 爱吃鱼......")

    def sleep(self):
        print("self",id(self))
        print(f"{self.color} 的 {self.name} 在睡觉.....")
        self.eat()

    @classmethod
    def drink(cls):
        print("喝水",cls.__name__,cls.country)

    @staticmethod
    def add(a,b):
        print("小猫 求和 的操作")
        return a+b


print("---------静态方法-------------")
r = Cat.add(10,20)
print(r)



print("---------类方法-------------")


Cat.drink()





print("---------实例方法-------------")

c1=Cat("橘猫","橘色")
# print("c1",id(c1))
# c1.sleep()

print("--------------------")
c2=Cat("波斯猫","棕色")
print("c2",id(c2))
c2.sleep()
c2.drink() # 对象调用类方法
print(c2.add(20, 70)) # 对象调用静态方法


# Cat.eat(c1)








