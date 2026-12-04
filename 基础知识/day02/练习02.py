"""
@Author: 匿名用户
@Date: 2026/12/2 16:25
@Desc: 
"""
# d = {"a": 1, "b": 2}
# # 获取不存在的key的value，并且不报错
# print(d.get("c"))
# d["c"] = 3
# print(d["c"])

# 统计每个单词出现的次数
s = "apple banana apple cherry banana apple"
# d = {}
# for i in s:
#     if d.get(i) is None:
#         d[i] = 1
#     else:
#         d[i] += 1
# print(d)
# from collections import Counter
# temp = Counter(s.split())
# print(temp)

# 给定列表 lst = [3, 1, 2, 3, 1, 4]，去重后保持原列表首次出现的顺序。
# lst = [3, 1, 2, 3, 1, 4]
# # temp = list(set(lst))
# # 保序去重
# temp = list(dict.fromkeys(lst))
# print(temp)

# a = {1, 2, 3, 4}，b = {3, 4, 5, 6}，求交集、并集、差集、对称差集，并说明哪些是原地操作。
# a = {1, 2, 3, 4}
# b = {3, 4, 5, 6}
# # 并集
# print(a | b)
# # 交集
# print(a & b)
# # 差集
# print(a - b)
# # 对称差集
# print(a ^ b)

# d = {}
# print(type(d))
# s = set()
# print(type(s))

# list1 = [1, 2, 3, 4, 5]，list2 = [4, 5, 6, 7]，求两个列表的共同元素和仅在 list1 中的元素。
# list1 = [1, 2, 3, 4, 5]
# list2 = [4, 5, 6, 7]
# temp1 = set(list1) & set(list2)
# temp2 = set(list1) - set(list2)
# print(temp1)
# print(temp2)

# 构造一个嵌套字典，按学生姓名分组，内层记录各科成绩。
"""{
    "name": {
        "a": 10
        "b": 20
    }
}
"""
# list集合，内嵌tuple元组
# records = [
#     ("Alice", "Math", 90),
#     ("Bob", "Math", 85),
#     ("Alice", "English", 92),
#     ("Bob", "English", 78),
# ]
# temp = {}
# for val in records:
#     sc = { val[1]: val[2] }
#     if temp.get(val[0]):
#         temp[val[0]].update(sc)
#     else:
#         temp[val[0]] = sc
# for name, subject, score in records:
#     temp.setdefault(name, {})[subject] = score
# print(temp)

# 不确定元组数量的解包操作
# point = (10, 20, 30, 40, 50)
# x, y, *rest = point
# print(x, y, rest) # 10 20 [30, 40, 50]

# name = { "name": "匿名用户", "age": 18, "gender": "男" }
# city = None
# city["a"] = 1
# print(city)








