"""
@Author: 匿名用户
@Date: 2026/12/9 08:19
@Desc: 类和对象相关测试01

0.什么是函数的一等公民
能赋值、能存储在内存、
可以像普通对象一样 赋值、返回 存储到容器中
1.person_data = [
    {"name": "安琪拉", "age": 26, "salary": 15001},
    {"name": "米莱迪", "age": 27, "salary": 14002},
    {"name": "妲己", "age": 29, "salary": 15009},
    {"name": "虞姬", "age": 22, "salary": 13006},
    {"name": "小乔", "age": 21, "salary": 15003}
]
 获取薪资最高的3个员工信息

 排序 首先按照年龄从大到小 再按照薪资从小到大

 获取每一个薪资 并+10000

 年龄汇总



2.定义一个名为 Dog 的类，该类有两个实例属性 name（名字）和 age（年龄），以及一个方法 bark（叫），bark 方法打印出 "Woof! "。
  定义一个静态方法 能获取任意整数的偶数和
  创建一个 Dog 类的对象，并调用 bark 方法。
  调用求和的方法
 扩展：在bark 方法中打印"Woof! My name is [name] and I am [age] years old."，其中name和age访问实例属性



3.定义一个类 Point 含有两个实例属性 x ,y 定义一个实例方法  获取两点间距离
"""
import math

erson_data = [
    {"name": "安琪拉", "age": 26, "salary": 15001},
    {"name": "米莱迪", "age": 27, "salary": 14002},
    {"name": "妲己", "age": 29, "salary": 15009},
    {"name": "虞姬", "age": 22, "salary": 13006},
    {"name": "小乔", "age": 21, "salary": 15003}
]
import heapq, functools
# 获取薪资最高的3个员工信息
max_salary = heapq.nlargest(3, erson_data, key=lambda x: x['salary'])
print(max_salary, "获取薪资最高的3个员工信息")
# 排序 首先按照年龄从大到小 再按照薪资从小到大
sort_data = sorted(erson_data, key=lambda x: (-x['age'], x['salary']))
print(sort_data)
# 获取每一个薪资 并+10000
salary_add = map(lambda x: x['salary'] + 10000, erson_data)
print(list(salary_add))
# 年龄汇总
sum_age = functools.reduce(lambda x, y: x + y, map(lambda m: m['age'], erson_data))
print(sum_age)
print("分割线".center(50, "*"))

# 定义一个名为 Dog 的类，该类有两个实例属性 name（名字）和 age（年龄），以及一个方法 bark（叫），bark 方法打印出 "Woof! "。
#   定义一个静态方法 能获取任意整数的偶数和
#   创建一个 Dog 类的对象，并调用 bark 方法。
#   调用求和的方法
#  扩展：在bark 方法中打印"Woof! My name is [name] and I am [age] years old."，其中name和age访问实例属性
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print(f"Woof! My name is {self.name} and I am {self.age} years old.")
    @staticmethod
    def sum_int(*args): # 获取任意整数的偶数和
        if len(args) == 0: return 0
        return functools.reduce(lambda x, y: x + y, filter(lambda m: m % 2 == 0, args))
dog1 = Dog("布奇", 2)
dog1.bark()
print(dog1.sum_int(1, 5, 6, 98))
print("分割线".center(50, "*"))

# 定义一个类 Point 含有两个实例属性 x ,y 定义一个实例方法  获取两点间的距离
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def distance(self):
        return abs(self.y - self.x) # 获取绝对值
    def pointDistance(self, point):
        return math.sqrt(abs(point.x - self.x) ** 2 + abs(point.y - self.y) ** 2)
p1 = Point(-1, 2)
p2 = Point(5, 6)
print(p1.distance())
print(p1.pointDistance(p2))
