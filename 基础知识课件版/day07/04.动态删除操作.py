"""
动态删除类的属性和方法
    删除类属性
    删除类方法
    删除静态方法
    删除实例方法
    删除实例属性
    del 类名.属性名  或  delattr(类名, '属性名')
    del 对象.属性名  或  delattr(对象, '属性名')
"""
class Dog:
    country="中华田园"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print(f"{self.name}小狗爱吃 骨头")

    @classmethod
    def run(cls):
        print("小狗跑......")

    @staticmethod
    def drink():
        print("小狗喝水......")


print(Dog.__dict__)
#删除类属性

# del Dog.country

# delattr(Dog,'country')
# print(Dog.country)


del Dog.run
delattr(Dog, "drink")
delattr(Dog, "eat")

print(Dog.__dict__)

d1=Dog("旺财",3)
print(d1.__dict__)
# 删除实例属性
del d1.name
print(d1.__dict__)



