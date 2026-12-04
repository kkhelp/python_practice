"""
@Author: 匿名用户
@Date: 2026/12/2 18:57
@Desc: 
"""
# # 推到生成list列表集合
list1 = [i * i for i in range(1, 11)] # 生成1-10的平方数列表
print(list1) # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# # 根据列表推导生成列表集合
list2 = [i -1 for i in list1] # 生成list1中每个元素减1的列表
print(list2) # [0, 3, 8, 15, 24, 35, 48, 63, 80, 99]
# # 有条件的
list3 = [i for i in list1 if i % 2 == 0] # 生成list1中所有偶数的列表
print(list3) # [4, 16, 36, 64, 100]
# # 包含多个循环的列表推导
list4 = [(i, j) for i in list1 for j in list3] # 生成list1和list3中所有元素的组合列表
print(list4) # [(1, 4), (1, 16), (1, 36), (1, 64), (1, 100), (4, 4), (4, 16)...]

# list1 = [1,2,3,4,5]
# list2 = ['a','b','c','d','e']
# p = zip(list1,list2)
# list3 = list(p)
# print(type(p))
# print(list3)
# print(lsit1)

s = "hello world"
for i in s:
    print(i, end="--")