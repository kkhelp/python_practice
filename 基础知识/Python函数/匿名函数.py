"""
@Author: 匿名用户
@Date: 2026/12/8 14:39
@Desc: 匿名函数
"""
import heapq, functools

students = [
    {"name": "Alice",   "gender": "female", "age": 18, "score": 92.5},
    {"name": "Bob",     "gender": "male",   "age": 19, "score": 85.0},
    {"name": "Cathy",   "gender": "female", "age": 20, "score": 88.5},
    {"name": "David",   "gender": "male",   "age": 18, "score": 76.0},
    {"name": "Eva",     "gender": "female", "age": 21, "score": 95.0},
    {"name": "Frank",   "gender": "male",   "age": 19, "score": 81.5},
    {"name": "Grace",   "gender": "female", "age": 20, "score": 89.0},
    {"name": "Henry",   "gender": "male",   "age": 22, "score": 73.5},
    {"name": "Ivy",     "gender": "female", "age": 18, "score": 90.0},
    {"name": "Jack",    "gender": "male",   "age": 21, "score": 84.5},
]

# print(len(students))  # 输出 10
# 匿名函数作为内置函数的参数
# sorted：排序
# 根据 age 排序
sortByAge = sorted(students, key=lambda l: l["age"])
# print(sortByAge)
sortByAgeScore = sorted(students, key=lambda l: (l["age"], l["score"]))
# print(sortByAgeScore)

#     filter：过滤筛选 返回值是一个filter迭代器
# 筛选出 gender=‘male’的信息
filterByGenderMale = filter(lambda l: l["gender"] == "male", students)
print(list(filterByGenderMale))
#     map：映射转换
mapByAge = map(lambda l: l["age"] + 10, students)
print(list(mapByAge))

# 匿名函数作为标准库函数的参数
# 也可以作为标准库函数的参数：
#     标准库中一些好用的函数：
#     functools.reduce：对可迭代对象进行累积计算
#     heapq.nlargest：找出可迭代对象中最大的 n 个元素
#     heapq.nsmallest：找出可迭代对象中最小的 n 个元素
# 计算所有学生成绩总和
sumScore = functools.reduce(lambda m,n: m+n, map(lambda l: l["score"], students))
print(sumScore)
# 获取成绩最好的学生
maxScore = heapq.nlargest(1, students, key=lambda l: l["score"])
print(maxScore)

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
def calculate(num, func):
    return func(num)
print(calculate(-5, lambda n: abs(n)), "求绝对值")
print(calculate(10, lambda n: round(n**0.5, 2)), "平方根")
print("分割线".center(46, "="))

employees = [
    {"name": "Alice", "age": 18, "salary": 15200.0},
    {"name": "Bob",   "age": 19, "salary": 5800.0},
    {"name": "Cathy", "age": 20, "salary": 6100.0},
    {"name": "David", "age": 18, "salary": 5000.0},
    {"name": "Eva",   "age": 21, "salary": 6500.0},
    {"name": "Frank", "age": 19, "salary": 5600.0},
    {"name": "Grace", "age": 20, "salary": 6200.0},
    {"name": "Henry", "age": 22, "salary": 7000.0},
    {"name": "Ivy",   "age": 18, "salary": 5100.0},
    {"name": "Jack",  "age": 21, "salary": 6400.0},
]

# print(len(employees))  # 输出 10

# （1）按照薪资从高到低排序
sortBySalary = sorted(employees, key=lambda l: l["salary"])
print(sortBySalary)
# 2）找出年龄最小的员工
minAge = heapq.nsmallest(1, employees, key=lambda l: l["age"])
print(minAge)
# 3）找出薪资前3高的员工
maxSalarySan = heapq.nlargest(3, employees, key=lambda l: l["salary"])
print(maxSalarySan)
# 4）找出薪资低于15000的员工
filterSalary = filter(lambda l: l["salary"] < 15000, employees)
print(list(filterSalary))
# 求所有员工的薪资总和
sumSalary = functools.reduce(lambda n, m: n + m, map(lambda l: l["salary"], employees))
print(sumSalary)


