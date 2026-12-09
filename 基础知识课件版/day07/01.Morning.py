"""
0.什么是函数的一等公民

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
  定义一个静态方法 能获取任意个 整数 的 偶数和
  创建一个 Dog 类的对象，并调用 bark 方法。
  调用求和的方法
 扩展：在bark 方法中打印"Woof! My name is [name] and I am [age] years old."，其中name和age访问实例属性


3.定义一个类 Point 含有两个实例属性 x ,y 定义一个实例方法  获取两点间距离
"""
'''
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
'''
person_data = [
    {"name": "安琪拉", "age": 26, "salary": 15001},
    {"name": "米莱迪", "age": 22, "salary": 14002},
    {"name": "妲己", "age": 21, "salary": 15009},
    {"name": "虞姬", "age": 22, "salary": 13006},
    {"name": "小乔", "age": 21, "salary": 15003}
]
# 获取薪资最高的3个员工信息
from heapq import nlargest
r1 = nlargest(3,person_data,key=lambda x:x["salary"])
print("r1",r1)


# 排序 首先按照年龄从大到小 再按照薪资从小到大
for person in person_data:
    print("排序前:",person)

new_persons = sorted(person_data,key=lambda x:(-x['age'],x['salary']))

for new_person in new_persons:
    print("排序后-->:",new_person)

#  获取每一个薪资 并+10000

m_result = map(lambda x:x['salary']+10000,person_data)
print("m_result",list(m_result))

# 年龄汇总
from functools import reduce

total_age = reduce(lambda x,y:x+y['age'],person_data,0)
print("total_age",total_age)

'''
2.定义一个名为 Dog 的类，该类有两个实例属性 name（名字）和 age（年龄），以及一个方法 bark（叫），bark 方法打印出 "Woof! "。
  定义一个静态方法 能获取任意个 整数 的 偶数和
  创建一个 Dog 类的对象，并调用 bark 方法。
  调用求和的方法
 扩展：在bark 方法中打印"Woof! My name is [name] and I am [age] years old."，其中name和age访问实例属性

'''
class Dog:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def bark(self):
        print(f"Woof! My name is [{self.name}] and I am [{self.age}] years old.")

    @staticmethod
    def get_sum(*nums):
        # sum=0
        # for num in nums:
        #     if num%2==0:
        #        sum+=num
        # return sum
        return sum([i for i in nums if i %2==0])

d1=Dog("旺财",3)

d1.bark()

sum = Dog.get_sum(1,2,3,4,5,6,7)
print("总和是:",sum)
'''
3.定义一个类 Point 含有两个实例属性 x ,y 定义一个实例方法  获取两点间距离
'''

class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def get_distance2(self,point1,point2):
        distance=((point1.x-point2.x)**2+(point1.y-point2.y)**2)**0.5
        return distance

    def get_distance(self,point):
        distance = ((self.x - point.x) ** 2 + (self.y - point.y) ** 2) ** 0.5
        return distance

p1=Point(10,20)
p2=Point(20,30)


d3=p1.get_distance(p2)
print("d3=",d3)

# d1=p1.get_distance2(p1,p2)
# print("d1",d1)
# d2=p2.get_distance2(p1,p2)
# print("d2",d2)





