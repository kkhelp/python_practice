"""
@Author: 匿名用户
@Date: 2026/12/2 21:03
@Desc: 
"""
# 创建列表
# 方式一：
# list1 = ["Alice", "Bob", "Charlie", "David"]
# # 方式二：使用range()
# list2 = list(range(10))
# print(list2) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# # 方式三：使用字符串列表
# list3 = list("Hello World")
# print(list3) # ['H', 'e', 'l', 'l', 'o', ' ', 'W', 'o', 'r', 'l', 'd']
# # 方式四：创建空列表
# list4 = list()
# print(list4) # []
# list5 = []
# print(list5) # []

# # 列表添加元素
list1 = ["Alice", "Bob", "Charlie", "David"]
# # 末尾追加元素
# list1.append("Emma")
# print(list1) # ['Alice', 'Bob', 'Charlie', 'David', 'Emma']
# # 指定位置插入元素
# list1.insert(1, "Emma") # 在索引 1 位置插入元素，原索引 1 及其后面元素往后移
# print(list1) # ['Alice', 'Emma', 'Bob', 'Charlie', 'David']

# # 删除列表元素
# # 指定索引删除元素
# del list1[0]
# print(list1) # ['Bob', 'Charlie', 'David']
# # 通过切片删除元素
# del list1[0:2]
# print(list1) # ['Charlie', 'David']
# # 使用remove()删除指定元素
# list1.remove("Alice")
# list1.remove(list1[0])
# print(list1) # ['Bob', 'Charlie', 'David']
# # 使用pop()删除指定索引的元素
# list1.pop() # 默认删除末尾元素
# print(list1) # ['Alice', 'Bob', 'Charlie']
# list1.pop(2)
# print(list1) # ['Alice', 'Bob', 'David']
# # 清空列表元素
# list1.clear()
# print(list1) # []

# 修改列表元素
# 通过下标修改
# list1[0] = 20
# print(list1) # [20, 'Bob', 'Charlie', 'David']
# # 通过切片修改多个元素
# list1[1:3] = [10, 20, 30]
# print(list1) # ['Alice', 10, 20, 30, 'David']

"""
列表排序、反转
"""
# import random
# 在1~99范围内生成随机10个数
# nums = random.sample(range(1, 100), 10)
# nums = [42, 7, 19, 88, 3, 56, 71, 24, 95, 11]
# print(f"{nums} 原列表")
# # 原地反转，改变源列表 list.reverse() 没有传参
# nums.reverse()
# print(nums) # [11, 95, 24, 71, 56, 3, 88, 19, 7, 42]
# # 反转迭代器 reversed
# # 返回迭代器，需要手动list()进行列表转换，不改变原list
# # 此方法也适用于tuple、str、range等任何可迭代对象
# revers_nums = reversed(nums)
# print(revers_nums) # <list_reverseiterator object at 0x000001F9281FA860>
# print(list(revers_nums)) # [42, 7, 19, 88, 3, 56, 71, 24, 95, 11]
# # 反转迭代器返回值只能消耗一次，再次转list得到[]列表
# print(list(revers_nums)) # []
# # 使用切片反转list列表
# # 返回新的list，不改变原list
# # 此方法适用于序列(list/tuple/str)
# qie_nums = nums[::-1]
# print(qie_nums) # [42, 7, 19, 88, 3, 56, 71, 24, 95, 11]

# 原地排序，改变原列表 list.sort(key = None, reverse=False)
# 会改变原列表，只能使用关键字进行传参
# reverse=False升序 reverse=True降序 都是整体反转
# key传函数 对每个元素进行调用，依据函数返回值进行排序
# nums.sort() # 升序
# print(nums, "升序") # [3, 7, 11, 19, 24, 42, 56, 71, 88, 95]
# nums.sort(reverse=True) # 降序
# print(nums, "降序") # [95, 88, 71, 56, 42, 24, 19, 11, 7, 3]
# str_list = ["apple", "banana", "cherry", "date", "elderberry", "acorn"]
# str_list.sort(key=len) # 按元素长度升序排序
# print(str_list, "按元素长度升序排序") # ['date', 'apple', 'acorn', 'banana', 'cherry', 'elderberry']
# str_list.sort(key=lambda x: x[0]) # 按首字母升序排序
# print(str_list, "按首字母升序排序") # ['apple', 'acorn', 'banana', 'cherry', 'date', 'elderberry']
# str_list.sort(key=lambda x: x[0:2]) # 根据前两个字母升序排序
# print(str_list, "根据前两个字母升序排序") # ['acorn', 'apple', 'banana', 'cherry', 'date', 'elderberry']
# # 使用sorted()排序，返回新的list，不改变原list
# # sorted(iterable, key=None, reverse=False) iterable 位置传，其余 keyword-only
# new_nums = sorted(nums) # 升序
# print(new_nums, "升序") # [3, 7, 11, 19, 24, 42, 56, 71, 88, 95]
# print(nums, "原列表") # [95, 88, 71, 56, 42, 24, 19, 11, 7, 3]

"""
zip函数
"""
list1 = [1, 2, 3, 4, 5]
list2 = ['a', 'b', 'c', 'd', 'e']
# zip()函数将两个或多个可迭代对象打包成一个元组
# 返回一个zip对象，zip对象是一个迭代器
# 需要使用list()函数将其转换为列表
zipped =  zip(list1, list2)
print(zipped, type(zipped))
zip_list = list(zipped)
print(zip_list)
for z in zipped:
    print(z, end="--") # 不会输出，因为zip对象已经被消耗完了
