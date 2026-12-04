"""
@Author: 匿名用户
@Date: 2026/12/2 16:40
@Desc: dict
"""
#
# d1 = {"a": 1, "b": 2}
# d2 = {"b": 3, "c": 4}
#
# print(d1.get("c") is None)

# temp = {}
# for (k, v) in d1.items():
#     temp[k] = v
# for (k, v) in d2.items():
#     temp[k] = v
# print(temp)

# for (k, v) in d1.items():
#     d2[k] = v
# print(d2)

# temp = { **d1, **d2 }
# print(temp)

# 创建空字典dict
# d1 = { "name": "匿名用户", "age": 18, "gender": "男" }
# d2 = dict()
# print(type(d1), type(d2)) # <class 'dict'> <class 'dict'>

# len(dict) 返回字典中键值对的数量
# dict[key] 返回字典中指定键的值，如果键不存在，则抛出KeyError异常
# dict.get(key[, default]) 返回字典中指定键的值，如果键不存在，则返回默认值default，如果未指定默认值，则返回None
# print(d1.get('name', '大a')) # 匿名用户
# dict.update([other]) 将字典other中的键值对更新到当前字典中，如果键已存在，则更新其值，如果键不存在，则添加新的键值对
# dict.keys() 返回字典中所有键的视图对象，可遍历
# for k in d1.keys()
# dict.values() 返回字典中所有值的视图对象，可遍历
# for v in d1.values()
# dict.items() 返回字典中所有键值对的视图对象，视图对象是可迭代的，可以使用for循环遍历
# for k, v in d1.items()
# dict.pop(key[, default]) 删除字典中指定键的键值对，并返回该键的值，如果键不存在，则返回默认值default，如果未指定默认值，则抛出KeyError异常
# dict.popitem() 删除字典中最后一个键值对，并返回该键值对，如果字典为空，则抛出KeyError异常
# del dict[key] 删除字典中指定键的键值对，如果键不存在，则抛出KeyError异常
# dict.clear() 删除字典中所有键值对
# dict.copy() 返回字典的浅拷贝
# dict.fromkeys(seq[, value]) 创建一个新字典，以序列seq中的元素作为键，value作为所有键的默认值，如果未指定value，则默认为None
# 无法使用dict.fromkeys()创建嵌套字典，因为所有键的默认值都是同一个对象，如果修改其中一个键的值，其他键的值也会被修改
# dt1 = dict.fromkeys(['a', 'b', 'c'], [1, 2, 3])
# print(dt1) # {'a': [1, 2, 3], 'b': [1, 2, 3], 'c': [1, 2, 3]}
# dt1['a'][0] = 20
# print(dt1) # {'a': [20, 2, 3], 'b': [20, 2, 3], 'c': [20, 2, 3]}

d1 = {"a": 1, "b": 2}
d2 = {"b": 20, "c": 30}
# 解包并合并字典，后面的字典会覆盖前面字典中相同的键
# print({**d1, **d2}) # {'a': 1, 'b': 20, 'c': 30}

# 函数调用中，使用**解包字典作为关键字传参
# info = { "name": "匿名用户", "age": 18, "gender": "男" }
# def print_info(name, age, gender):
#     print(f"姓名：{name}，年龄：{age}，性别：{gender}")
# print_info(**info) # 姓名：匿名用户，年龄：18，性别：男
# 解包字典作为关键字传参时，字典的键必须与函数的参数名一致，否则会抛出TypeError异常
# 可以和其他位置参数和关键字参数混合使用，但必须遵循参数顺序规则，位置参数必须在关键字参数之前

# 使用 *dict 展开字典的键
# print(*info) # name age gender

# 使用 | 操作符合并字典
# print(d1 | d2) # {'a': 1, 'b': 20, 'c': 30}
