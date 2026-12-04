"""
@Author: 匿名用户
@Date: 2026/12/4 8:20
@Desc: 列表函数练习
    -列表是有序可变的序列
    -元素可重复
    -有下表索引 0~n -1~-n
    -元素可以是不同的类型
"""
# 创建列表
list1 = [1,2,5,6,9,2,1,8]
list2 = list(range(1, 11))
list3 = list("Hello,World")
print(list1, list2, list3)
# 列表新增元素
# list1.append(22) # 列表末尾添加指定元素
# list1.insert(2, 99) # 列表指定下标位置添加指定元素

# 列表删除元素
# list1.pop() # 删除列表末尾元素
# list1.pop(-2) # 删除列表指定下标的元素
# list1.remove(2) # 删除列表指定元素，从开头到末尾查找第一个指定元素并删除
# 使用 del 删除列表元素
# del list1[0] # 删除 索引0 所在的元素
# del list1[1:3] # 通过切片删除1，2索引位置的元素

# 修改列表元素

print(list1)
