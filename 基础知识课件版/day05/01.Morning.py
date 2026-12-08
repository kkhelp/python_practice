"""
1.列表特点是什么? 有序  可变  不唯一
   现有列表 my_list = [10, 20, 30, 40, 50]，请编写代码实现：
    1.1 向列表末尾添加一个元素 60。
    1.2 取出列表中 的 30,40 两个元素元素。
    1.3 对列表排序
    1.4 计算列表中所有元素的和。
2.给定两个列表 `list1 = [1, 2, 3]` 和 `list2 = [4, 5, 6]`，使用列表推导式生成一个包含所有可能的元素对的列表，
   即 `[(1, 4), (1, 5), (1, 6), (2, 4), (2, 5), (2, 6), (3, 4), (3, 5), (3, 6)]

3.集合特点是什么?
  现有集合 set1 = {1, 2, 3, 4, 5} 和 set2 = {3, 4, 5, 6, 7} 。
    3.1 求这两个集合的并集
    3.2 求这两个集合的交集
    3.3 求这两个集合的差集
    3.4 求这两个集合的对称差集
    3.5 从 set1 中移除元素 3

4.创建一个集合 存储  10 个[30,39]范围内的随机数

5.字典的特点是什么?
  创建一个学生信息字典，包含：姓名、年龄、性别、成绩
  4.1获取字典中的姓名和成绩并打印
  4.2把成绩改成 100，年龄加 1
  4.3给学生添加一个键：city，值：北京
  4.4删除 gender 键
  4.5遍历输出所有键和值
"""
'''
1.列表特点是什么?
   现有列表 my_list = [10, 20, 30, 40, 50]，请编写代码实现：
    1.1 向列表末尾添加一个元素 60。
    1.2 取出列表中 的 30,40 两个元素元素。
    1.3 对列表排序
    1.4 计算列表中所有元素的和。
my_list = [20,10,40 , 30, 50]
print(my_list)
my_list.append(60)
print(my_list)# [10, 20, 30, 40, 50, 60]

print("取出列表中 的 30,40 两个元素元素",my_list[2:4])


# my_list.sort()

newlist=sorted(my_list)
print(newlist)
'''

'''
2.给定两个列表 `list1 = [1, 2, 3]` 和 `list2 = [4, 5, 6]`，使用列表推导式生成一个包含所有可能的元素对的列表，
   即 `[(1, 4), (1, 5), (1, 6), (2, 4), (2, 5), (2, 6), (3, 4), (3, 5), (3, 6)]
list1 = [1, 2, 3]
list2 = [4, 5, 6]

list3=[ (i,j) for i in list1 for j in list2]
print(list3)
'''

'''
3.集合特点是什么?  无序 可变  唯一
  现有集合 set1 = {1, 2, 3, 4, 5} 和 set2 = {3, 4, 5, 6, 7} 。
    3.1 求这两个集合的并集
    3.2 求这两个集合的交集
    3.3 求这两个集合的差集
    3.4 求这两个集合的对称差集
    3.5 从 set1 中移除元素 3


set1 = {1, 2, 3, 4, 5}
set2 = {3, 4, 5, 6, 7}

print("-----函数---")
print("并集",set1.union(set2))
print("交集",set1.intersection(set2))
print("差集",set1.difference(set2))
print("差集",set2.difference(set1))
print("对称差集",set2.symmetric_difference(set1))


print("-----符号---")
print("并集",set1 | set2)
print("交集",set1 & set2)
print("差集",set1 - set2)
print("差集",set2 - set1)
print("对称差集",set2 ^ set1)

print("set1",set1)
set1.remove(3)
print("set1",set1)
'''

'''

4.创建一个集合 存储  10 个[30,39]范围内的随机数
from random import randint

s1=set()
print("s1",s1)

while len(s1)<10:
    num = randint(30,39)
    print("num",num)
    s1.add(num)


print("s1",s1)
'''

'''
5.字典的特点是什么?
  创建一个学生信息字典，包含：姓名、年龄、性别、成绩
  4.1获取字典中的姓名和成绩并打印
  4.2把成绩改成 100，年龄加 1
  4.3给学生添加一个键：city，值：北京
  4.4删除 gender 键
  4.5遍历输出所有键和值

'''
d1={"name":"张三","age":20,"gender":"男","score":99.5}
print("d1",d1)

d2=dict(name="李四",age=30,gender='男',score=99)
print("d2",d2)

print(f"姓名{d2['name']},成绩:{d2.get('score')}")

d2['score']=100
d2['age']=d2['age']+1
print("d2",d2)

# d2['city']='北京'

d2.update({
    "city":"北京",
    "height":1.75,
    'age':18
})

print("d2",d2)

print("---------------------------------")

for key in d2.keys():
    print(key,d2.get(key))
print("---------------------------------")


for k in d2:
    print(k,d2[k])
print("---------------------------------")

for k,v in d2.items():
    print(k,v)