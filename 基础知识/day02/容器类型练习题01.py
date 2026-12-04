"""
@Author: 匿名用户
@Date: 2026/12/3 11:29
@Desc: 
"""
"""
nums = [3, 1, 2, 3, 4, 2, 5, 1]
请写一个函数，去除重复元素，并保持元素第一次出现的顺序。要求分别用以下两种方式实现：
使用 set 辅助；
不使用 set，只用列表操作。
"""
# nums = [3, 1, 2, 3, 4, 2, 5, 1]
def unique_set(nums):
    temp = set()
    for i in nums:
        if i in temp:
            nums.remove(i)
        else:
            temp.add(i)
    return nums
# print(unique_set(nums))
def unique_list(nums):
    temp = []
    for i in nums:
        if i not in temp:
            temp.append(i)
    return temp
# print(unique_list(nums))
"""
point = (10, 20)
请完成：
将 point 解包为 x 和 y；
交换 x 和 y 的值；
说明为什么元组可以作为字典的键，而列表通常不可以。
    字典的键要求不可变对象，元组是不可变对象，而列表是可变对象。
"""
# point = (10, 20)
# x, y = point
# x, y = y, x
# print(x, y)
"""
字典合并与冲突处理
d1 = {"a": 1, "b": 2}
d2 = {"b": 20, "c": 30}
请写代码合并这两个字典，要求：
如果键冲突，保留 d2 的值；
如果键冲突，将两个值相加；
分别用普通循环和字典解包/| 运算符实现其中一种方式。
"""
# d1 = {"a": 1, "b": 2}
# d2 = {"b": 20, "c": 30}
# 如果键冲突，保留 d2 的值；
# d1.update(d2)
# print(d1)

# for k, v in d1.items():
#     if k not in d2:
#         d2[k] = v
#     else:
#         d2[k] += v
# print(d2)

# 使用 | 操作符合并字典
# print(d1 | d2) # {'a': 1, 'b': 20, 'c': 30}

# temp = {*d1, *d2}
# for i in temp:
#     d1[i] = d1.setdefault(i, 0) + d2.setdefault(i, 0)
# print(d1)

"""
给定一个字符串列表：
words = ["apple", "banana", "apple", "orange", "banana", "apple"]
请使用字典统计每个单词出现的次数，并输出出现次数最多的单词。
进阶：使用 collections.Counter 再实现一次。
"""
# words = ["apple", "banana", "apple", "orange", "banana", "apple", "orange", "orange"]
# word_count = {}
# max_count = 1
# max_word = None
# for w in words:
#     if w in word_count:
#         word_count[w] += 1
#         (max_word, max_count) = (w, word_count[w]) if word_count[w] > max_count else (max_word, max_count)
#     else:
#         word_count[w] = 1
# print(word_count, max_word, max_count)

# from collections import Counter
# counter = Counter(words)
# print(counter.most_common(1))
# itera1 =  counter.elements()
# print(list(itera1))
# print(itera1)

"""
alice = {"Bob", "Charlie", "David", "Eve"}
bob = {"Charlie", "David", "Frank"}
请计算并输出：
两人的共同好友；
只属于 Alice 的好友；
只属于 Bob 的好友；
两人所有好友的并集；
两人好友的对称差集。
"""
# alice = {"Bob", "Charlie", "David", "Eve"}
# bob = {"Charlie", "David", "Frank"}
# print(alice & bob, "共同好友") # {'David', 'Charlie'}
# print(alice - bob, "只属于 Alice 的好友") # {'Eve', 'Bob'}
# print(bob - alice, "只属于 Bob 的好友") # {'Frank'}
# print(alice | bob, "两人所有好友的并集") # {'Eve', 'Bob', 'Frank', 'David', 'Charlie'}
# print(alice ^ bob, "两人好友的对称差集") # {'Eve', 'Bob', 'Frank'}

"""
嵌套字典取值与更新
users = {
    "alice": {"age": 25, "city": "Beijing"},
    "bob": {"age": 30}
}
请写一个函数：
get_or_create_city(users, name, default_city)
要求：
如果用户存在但缺少 city，为其添加 city；
如果用户不存在，创建该用户并设置 city；
返回最终的城市；
不要修改无关字段。
"""
# users = {
#     "alice": {"age": 25, "city": "Beijing"},
#     "bob": {"age": 30}
# }
def get_or_create_city(users, name, default_city):
    # 简单类型校验
    if not isinstance(name, str) or not isinstance(default_city, str):
        raise ValueError("name or default_city must be a string")
    # 如果用户不存在，初始化用户数据
    if name not in users:
        users[name] = {"age": None, "city": default_city}
    # 获取可能用户的数据
    user = users.get(name)
    if name in users: # 如果用户存在
        city = user.get("city")
         # 判断city是否存在，不存在则初始化
        user["city"] = default_city if not city else city
    return user["city"]

# print(get_or_create_city(users, "laz", "shenzhen"))
# print(users, "用户数据")

"""
列表推导式与字典推导式
nums = [1, 2, 3, 4, 5, 6]
请分别用推导式完成：
生成每个数的平方列表；
生成只包含偶数的列表；
生成字典 {x: x*x for x in nums}，但只包含奇数；
生成一个字典，键为原数字，值为该数字是否为偶数。
"""
# nums = [1, 2, 3, 4, 5, 6]
# print([i ** 2 for i in nums], "每个数的平方列表")
# print([i for i in nums if i % 2 == 0], "只包含偶数")
# print({ i: i * i for i in nums if i % 2 == 1 })
# print({ i: i % 2 == 0 for i in nums })

"""
容器排序与多条件排序
给定学生列表：
students = [
    {"name": "Alice", "score": 90, "age": 20},
    {"name": "Bob", "score": 75, "age": 22},
    {"name": "Charlie", "score": 90, "age": 19},
    {"name": "David", "score": 85, "age": 20},
]
请写代码实现：
按分数从高到低排序；
分数相同时，按年龄从小到大排序；
使用 sorted 和 lambda 完成；
输出排序后的姓名列表。
"""
# students = [
#     {"name": "Alice", "score": 90, "age": 20},
#     {"name": "Bob", "score": 75, "age": 22},
#     {"name": "Charlie", "score": 90, "age": 19},
#     {"name": "David", "score": 85, "age": 20},
# ]
# sort_students = sorted(students, key=lambda x: (x["score"], x["age"]))
# for item in sort_students:
#     print(item)
# print(sort_students)

"""
请回答并写代码验证：
元组本身不可变，但如果元组中包含列表，列表内容是否可以修改？
列表内容可以修改，因为元组存储的是指向列表的地址
frozenset 和 set 有什么区别？

为什么 dict 的键必须是可哈希的？
因为dict的键是不可重复的
下面代码是否合法？为什么？
t = (1, 2, [3, 4])
t[2].append(5)
合法，没有修改列表的地址
"""
# t = (1, 2, [3, 4])
# print(t)
# t1 = frozenset(t)
# t1[2].append(5) # 无法修改成功
# print(t1)
# 冻结集合 frozenset
# list1 = [1, 5,3,5,1,57,2]
# # 会去重
# new_list = frozenset(list1)
# print(list1, new_list)

"""
给定一个包含大量用户 ID 的列表：
ids = [1001, 1002, 1001, 1003, 1002, 1004, ...]
请设计一个方案完成以下任务，并说明为什么选择对应的容器：
判断某个 ID 是否已经出现过；
    转成集合set，查询快
统计每个 ID 出现的次数；
    转成字典，统计计数
按出现次数从高到低输出前 3 个 ID；
    
如果数据量很大，为什么用 set 判断存在性通常比用 list 更快？
    set直接用哈希值去获取，list需要循环遍历查找
如果需要保持 ID 第一次出现的顺序，应该选择什么容器或组合方案？
    使用字典dict，它是有序的
"""
ids = [1001, 1002, 1001, 1003, 1002, 1004, 1005]
dict_ids = {}
for id in ids:
    if id not in dict_ids:
        dict_ids[id] = 1
    else:
        dict_ids[id] += 1
print(dict_ids)
# 判断id是否出现过
print(dict_ids.get(1001)) # 不为None表示出现过
# 按出现次数排序，并取出前三个id
sort_ids = sorted(dict_ids.items(), key=lambda kv: kv[1], reverse=True)
print(list(i[0] for i in sort_ids[:3]))
#
