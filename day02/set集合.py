"""
@Author: 17932
@Date: 2026/12/2 15:56
@Desc:
    set相比dict是key值的集合，key值不能重复，所以set是不重复的
    set是无序的
    set保存的值需是不可变对象
"""
# 使用set()函数创建集合
# {}创建的是字典dict而不是集合set
# set1 = set()
# set2 = {}
# print(type(set1), type(set2)) # <class 'set'> <class 'dict'>

# x in set 判断x是否在集合中
# len(set) 返回集合中元素的个数
# for x in set 遍历集合中的元素
# max(set) min(set) 返回集合中最大值和最小值
# sum(set) 返回集合中所有元素的和，只能用于数值类型的集合

# 向集合中添加元素
# set.add(x) 将元素x添加到集合中，如果x已经存在于集合中，则不进行任何操作
# set1.add(10)
# # set.update(iterable) 将可迭代对象中的元素添加到集合中
# set1.update(['a', 'b', 'c'])
# print(set1)

set1 = {10, 20, 30}
set2 = {30, 40}
# 
temp = set1.union(set2)
print(temp)

#
# # 删除集合元素
# # set.remove(x) 将元素x从集合中删除，如果x不存在于集合中，则抛出KeyError异常
# set1.remove(10)
# # set.discard(x) 将元素x从集合中删除，如果x不存在于集合中，则不进行任何操作
# # 不确定元素是否在集合中时，使用discard()方法可以避免抛出异常
# set1.discard(10) # 不进行任何操作
# print(set1) # {'b', 'c', 'a'}
# # set.pop() 随机删除集合中的一个元素，并返回该元素，如果集合为空，则抛出KeyError异常
# # 因为set是无序的，所以无法确定删除的是哪个元素
# set1.pop()
# # set.clear() 删除集合中的所有元素
# set1.clear()
# print(set1) # set()

# set1 = {11, 12, 13, 21}
# set2 = {13, 14, 15}
# # 集合的交集、并集、差集
# # set1 & set2 返回set1和set2的交集
# print(set1 & set2) # {13}
# # set1 | set2 返回set1和set2的并集
# print(set1 | set2) # {21, 11, 12, 13, 14, 15}
# # set1 - set2 返回set1和set2的差集
# print(set1 - set2) # {11, 12, 21}
# # set1 ^ set2 返回set1和set2的对称差集，即在set1或set2中但不在两者交集中的元素
# print(set1 ^ set2) # {11, 12, 14, 15, 21}

# set.intersection(set1,...) # 返回set1和set2的差集
# 类似 set1 - set2
# temp = set1.difference(set2)
# print(temp)
# set1.difference_update(set2) # 将set1和set2的差集赋值给set1
# print(set1) # {11, 12, 21}
# temp = set1.intersection(set2) # 返回set1和set2的交集
# print(temp)
# set1.intersection_update(set2) # 将set1和set2的交集赋值给set1
# print(set1) # {13}

# 添加元素
# set1.add(10)
# set1.add(11)
# set1.add(12)
# set1.add(10)
# print(set1) # {10, 11, 12}
# # 移除元素
# set1.remove(10)
# print(set1) # {11, 12}
# # print(sum(set1))
# # print(max(set1))
# # print(min(set1))
# set2 = { 'a', 'b', 'c' }
# # print(set1 + set2)
#
# list1 = [1,2,3,4,5]
# list2 = list1 * 2
# print(list2)