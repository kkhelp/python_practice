"""
@Author: 匿名用户
@Date: 2026/12/7 08:29
@Desc: 容器相关测试
1.列表特点是什么?
可重复、元素不唯一、元素可修改、元素的类型可不同、有索引、元素有序（按元素插入顺序排序）
   现有列表 my_list = [10, 20, 30, 40, 50]，请编写代码实现：
    1.1 向列表末尾添加一个元素 60。
    1.2 取出列表中 的 30,40 两个元素元素。
    1.3 对列表排序
    1.4 计算列表中所有元素的和。
2.给定两个列表 `list1 = [1, 2, 3]` 和 `list2 = [4, 5, 6]`，使用列表推导式生成一个包含所有可能的元素对的列表，
   即 `[(1, 4), (1, 5), (1, 6), (2, 4), (2, 5), (2, 6), (3, 4), (3, 5), (3, 6)]

3.集合特点是什么?
set: 无序、可变、元素不重复、
  现有集合 set1 = {1, 2, 3, 4, 5} 和 set2 = {3, 4, 5, 6, 7} 。
    3.1 求这两个集合的并集
    3.2 求这两个集合的交集
    3.3 求这两个集合的差集
    3.4 求这两个集合的对称差集
    3.5 从 set1 中移除元素 3

4.创建一个集合 存储  10 个[30,39]范围内的随机数

5.字典的特点是什么?
dict: 由键值对形式存储、键不可变，值可变，python3.7及之后有序、键唯一、值不唯一、
  创建一个学生信息字典，包含：姓名、年龄、性别、成绩
  4.1获取字典中的姓名和成绩并打印
  4.2把成绩改成 100，年龄加 1
  4.3给学生添加一个键：city，值：北京
  4.4删除 gender 键
  4.5遍历输出所有键和值
"""

# 现有列表 my_list = [10, 20, 30, 40, 50]，请编写代码实现：
#     1.1 向列表末尾添加一个元素 60。
#     1.2 取出列表中 的 30,40 两个元素元素。
#     1.3 对列表排序
#     1.4 计算列表中所有元素的和。
my_list = [10, 20, 30, 40, 50]
my_list.append(60)
print(my_list, "向列表末尾添加一个元素 60")
my_list1 = my_list[2:4]
print(my_list1, "取出列表中 的 30,40 两个元素元素")
my_list.sort()
print(my_list, "对列表排序")
print(sum(my_list), "计算列表中所有元素的和")

# 给定两个列表 `list1 = [1, 2, 3]` 和 `list2 = [4, 5, 6]`，使用列表推导式生成一个包含所有可能的元素对的列表，
#    即 `[(1, 4), (1, 5), (1, 6), (2, 4), (2, 5) , (2, 6), (3, 4), (3, 5), (3, 6)]
list1 = [1, 2, 3]
list2 = [4, 5, 6]
# new_list = []
# for n in list1:
#     for m in list2:
#         new_list.append((n, m))
# new_list = [n for n in zip(list1, list2)]
# 使用推导式
new_list = [(n, m) for n in list1 for m in list2]
print(new_list, "包含所有可能的元素对的列表")

# 现有集合 set1 = {1, 2, 3, 4, 5} 和 set2 = {3, 4, 5, 6, 7} 。
#     3.1 求这两个集合的并集
#     3.2 求这两个集合的交集
#     3.3 求这两个集合的差集
#     3.4 求这两个集合的对称差集
#     3.5 从 set1 中移除元素 3
set1 = {1, 2, 3, 4, 5}
set2 = {3, 4, 5, 6, 7}
print(set1, "set1")
print(set1 | set2, "两个集合的并集")
print(set1 & set2, "两个集合的交集")
print(set1 - set2, "两个集合的差集")
print(set2 - set1, "两个集合的差集")
print(set2 ^ set1, "两个集合的对称差集")
# set1.remove(3) # 删除的元素不存在时报错
set1.discard(3) # 删除的元素不存在时不报错
print(set1, "从 set1 中移除元素 3")

# 创建一个集合 存储  10 个[30,39]范围内的随机数
from random import randint
# set_random = {randint(30, 39) for i in range(10) }
set_random = set()
while len(set_random) < 10:
    val = randint(30, 39)
    if val not in set_random:
        set_random.add(val)
print(set_random, "存储  10 个[30,39]范围内的随机数")

# 创建一个学生信息字典，包含：姓名、年龄、性别、成绩
#   4.1获取字典中的姓名和成绩并打印
#   4.2把成绩改成 100，年龄加 1
#   4.3给学生添加一个键：city，值：北京
#   4.4删除 gender 键
#   4.5遍历输出所有键和值
student_dict = {"name": "张三", "age": 18, "gender": "男", "grade": 98.0}
print(student_dict.get("name"), " 学生姓名")
print(student_dict.get("grade"), " 学生成绩")
student_dict["grade"] = 100.0
student_dict["age"] += 1
print(student_dict, "把成绩改成 100，年龄加 1")
student_dict["city"] = "北京"
print(student_dict, "给学生添加一个键：city，值：北京")
del student_dict["gender"]
print(student_dict, "删除 gender 键")
for k, v in student_dict.items():
    print(f"{k}: {v}")





