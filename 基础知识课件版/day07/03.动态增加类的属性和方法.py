"""
动态增加类的属性和方法
    增加类属性
    增加类方法
    增加静态方法
    增加实例方法
    对象增加实例方法

    动态增加实例属性
"""
import types


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age




# todo 增加类属性
Person.country="China"
print(Person.country)



# todo 增加类方法

@classmethod
def drink(cls):
    print(f"类方法执行了,类名是{cls.__name__}")


Person.d=drink


Person.d()

# todo 增加静态方法

@staticmethod
def sleep():
    print("静态方法执行了.......")

Person.s=sleep

Person.s()

print(Person.__dict__)

# todo 增加实例方法

def eat(self):
    print(f"{self.age} 的 {self.name} 爱吃 肠粉......")


Person.e=eat

p1=Person("张三",20)
p2=Person("李四",18)
p1.e()
p2.e()

# todo 给某个对象新增实例方法
def run(self):
    print(f"{self.name}在跑步.....")
p2.r=types.MethodType(run,p2)
p2.r()
# p1.r()
print("--------动态增加实例属性--------------")
p3=Person("安琪拉",20)
print(p3.__dict__)
p3.gender='女'
print(p3.__dict__)









