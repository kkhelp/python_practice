"""
@Author: 匿名用户
@Date: 2026/12/8 17:29
@Desc: 类和对象
"""
import types


"""
def func1(self):
    print("动态添加实例方法", self.name)
class Test01:

    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __str__(self):
        return f"[{self.name=}, {self.age=}]"
    # 对象的销毁器
    def __del__(self):
        print(f"__del__调用了...")
    # 访问不存在的属性时调用
    def __getattr__(self, name):
        if name.startswith('_'):
            raise AttributeError(name)
        print(f"__getattr__被调用 {name}")
        self.__dict__[name] = name.upper()
        return name
    # def __getattribute__(self, name):
    #     print(f"__getattribute__被调用，在访问属性：{name}")
    #     return super().__getattribute__(name)

t01 = Test01("张三", 16)
print(t01)
print(t01.color, "第一次访问不存在的实例属性 color")
print(t01.color, "再次访问实例属性 color")
# Test01.func1 = types.MethodType(func1, t01)
# Test01.func1 = func1
# t01.func1()
"""

"""
# 定义类
class Person:
    
    home = "earth"
    address = "地球"

    def __init__(self, name):
        self.name = name
        self.age = 18

    def eat(self):
        print(f"{self.name} is eating...")

    @classmethod
    def come_from(cls):
        print(f"I come from {cls.home}")

p1 = Person("张三")
del Person.eat
try:
    p1.eat()
except AttributeError:
    print("p1.eat() 被删除了")
# del p1.age # 删除实例属性
# delattr(p1, 'age') # 删除实例属性
# print(p1.age)
# del Person.home # 删除类属性
# delattr(Person, 'home')
# Person.come_from()
"""
# class Person:
#     __slots__ = ("name", "age", "height")
#     def __init__(self, name):
#         self.name = name
# p1 = Person("111")
# p1.age = 18
# p1.f = 20


# class Test11:
#
#     def __new__(cls, *args, **kwargs):
#         instance = super().__new__(cls)
#         print("__new__", id(instance))
#         return instance
#
#     def __init__(self, name):
#         self.name = name
#         print("__init__", id(self))
#
# test11 = Test11("aaa")
# print(test11.name, test11)

# w外部定义函数
# def eat(self):
#     print(f"{self.name} 会吃饭")
# class RenLei:
#     def __init__(self, name):
#         self.name = name
#     eat = eat # 赋值给类内部
#
# ren = RenLei("zhangsan")
# ren2 = RenLei("lisi")
# ren.eat()
# ren2.eat()



"""
1.定义一个矩形类 有长宽两个实例属性
  定义方法 返回 周长
  定义方法 返回 面积
  定义方法 返回 所有信息
  矩形的长:6 宽3 面积:18 周长:18
         
2.定义一个类 生日类 有三个属性 年 月 日
    定义一个方法 返回 生日是:xxxx年xx月xx日
    定义一个类员工类 有两个实例属性 name 生日  
    定义一个方法 返回信息
    张三 的 生日是:xxxx年xx月xx日 
"""
class Rectangle:

    def __init__(self, length, width):
        self.length = length
        self.width = width

    # 获取矩形的周长
    def getPerimeter(self):
        return (self.length + self.width) * 2
    # 获取矩形的面积
    def getArea(self):
        return self.length * self.width
    # 获取矩形的所有信息
    def __str__(self):
        return f"矩形的长:{self.length} 宽{self.width} 面积:{self.getPerimeter()} 周长:{self.getArea()}"

# rtg1 = Rectangle(6, 3)
# print(rtg1.getPerimeter(), "矩形周长")
# print(rtg1.getArea(), "矩形面积")
# print(rtg1)

# 定义一个类 生日类 有三个属性 年 月 日
# year, month, day
#     定义一个方法 返回 生日是:xxxx年xx月xx日
#     定义一个类员工类 有两个实例属性 name 生日
#     定义一个方法 返回信息
#     张三 的 生日是:xxxx年xx月xx日
class Birthday:
     def __init__(self, year, month, day):
         self.year = year
         self.month = month
         self.day = day
     def __str__(self):
         return f"生日是:{self.year}年{self.month}月{self.day}日"

class Employee:
    def __init__(self, name, birthday):
        self.name = name
        self.birthday = birthday
    def __str__(self):
        return f"{self.name} 的 {self.birthday}"

# btd = Birthday(2001, 12, 1)
# print(btd)
# el = Employee("张三", btd)
# print(el)

# 动态添加实例属性、实例方法、类属性、类方法
# types.MethodType()

# 动态删除

# 限制类的实例属性，不影响类属性
# __slots__ = [] 列表里指定属性名，表示创建的属性只能包含在__slots__中


