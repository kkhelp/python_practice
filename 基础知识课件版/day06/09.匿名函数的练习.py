"""
练习题1：
    定义函数 calculate(num, func):
                return func(num)
    定义匿名函数作为参数传给calculate，分别实现求绝对值、平方根、四舍五入保留最多两位小数
    提示：内置函数 abs,round(小数,保留的位数),

练习题2：
    现有一组数据如下：[{"name":"lily", "age":26, "salary": 15000}, {...}, {...},{...}]
    数据自己随意。
    通过匿名函数作为参数传给sorted，filter，map，reduce，nlargest,nsmallest等，分别实现
    （1）按照薪资从高到低排序
    （2）找出年龄最小的员工
    （3）找出薪资前3高的员工
    （4）找出薪资低于15000的员工
    （5）求所有员工的薪资总和
"""

'''
练习题1：
    定义函数 calculate(num, func):
                return func(num)
    定义匿名函数作为参数传给calculate，分别实现求绝对值、平方根、四舍五入保留最多两位小数
    提示：内置函数 abs,round(小数,保留的位数),

'''


def calculate(num, func):
    return func(num)


def f1(x):
    return abs(x)


r = calculate(-10, f1)
print(r)

r2 = calculate(9, lambda x: x ** 0.5)
print("r2:", r2)

r3 = calculate(3.6789, lambda x: round(x, 2))

print("r3:", r3)

# print(round(3.1234,2))#3.12
'''
练习题2：
    现有一组数据如下：[{"name":"lily", "age":26, "salary": 15000}, {...}, {...},{...}]
    数据自己随意。
    通过匿名函数作为参数传给sorted，filter，map，reduce，nlargest,nsmallest等，分别实现
    （1）按照薪资从高到低排序
    （2）找出年龄最小的员工
    （3）找出薪资前3高的员工
    （4）找出薪资低于15000的员工
    （5）求所有员工的薪资总和
'''
print("------------------------------")
data = [
    {"name": "lily", "age": 26, "salary": 12000},
    {"name": "bob", "age": 22, "salary": 13000},
    {"name": "jim", "age": 23, "salary": 15000},
    {"name": "marry", "age": 24, "salary": 17000},
    {"name": "alice", "age": 21, "salary": 16000},
]

for e in data:
    print("排序前:",e)

# new_data=sorted(data,key=lambda x:x["salary"],reverse=True)
new_data=sorted(data,key=lambda x:-x["salary"])

for e in new_data:
    print("排序后-->:",e)
print("---------------------------------------")

for e in data:
    print(e)
#    （2）找出年龄最小的员工
from heapq import nlargest,nsmallest

age_result = nsmallest(1,data,key=lambda x:x['age'])
print("年龄最小",age_result)

# 找出薪资前3高的员工

salary_result = nlargest(3,data,key=lambda x:x["salary"])
print("薪资最高的三个",salary_result)

# 找出薪资低于15000的员工

f_result = filter(lambda x:x['salary']<15000,data)
print("薪资低于15000的信息",list(f_result))


print("------求所有员工的薪资总和----")

from functools import reduce


# r = reduce(lambda x,y:x+y,[1,2,3,4,5])
# print(r)

# total_salary = reduce(lambda x,y:x['salary']+y['salary'],data) # 有问题

'''
x:{"name": "lily", "age": 26, "salary": 12000}
y:{"name": "bob", "age": 22, "salary": 13000}
25000+{"name": "jim", "age": 23, "salary": 15000},
第三次运算时 x:25000  x['salary'] 发生问题

---------
total_salary = reduce(lambda x,y:x+y['salary'],data,0)
x:0 y:{"name": "lily", "age": 26, "salary": 12000} 0+12000
12000+{"name": "bob", "age": 22, "salary": 13000}
'''

total_salary = reduce(lambda x,y:x+y['salary'],data,0)
print("总薪资:",total_salary)


# 通过map 获取列表内每一个字典的薪资 在对薪资进行汇总
m_result = map(lambda x:x['salary'],data)
print("总薪资:",sum(list(m_result)))








