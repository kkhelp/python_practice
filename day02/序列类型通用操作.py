"""
@Author: 匿名用户
@Date: 2026/12/2 20:20
@Desc: 
"""
# 序列类型之列表list
names = ["Alice", "Bob", "Charlie", "David", "Emma", "Frank", "Grace", "Henry", "Ivy", "Jack"]

# 通过索引访问序列类型的元素
print(names[0]) # Alice

# 通过切片访问序列类型的元素
# [开始索引:结束索引]不包含结束索引的元素，切片步长为 1
# 开始索引缺省表示从首位开始切片，结束索引缺省表示切片到末尾元素
print(names[1:3]) # ['Bob', 'Charlie']
print(names[:3]) # ['Alice', 'Bob', 'Charlie']
print(names[7:]) # ['Henry', 'Ivy', 'Jack']
# [开始索引::step]步长是step的绝对值，step为负数表示从末尾开始切片
print(names[::3]) # ['Alice', 'David', 'Grace', 'Jack']
print(names[::-3]) # ['Jack', 'Grace', 'David', 'Alice']

# 获取指定元素的索引
print(names.index("Jack"))
# 如果查找的元素不存在，抛出ValueError异常
# print(names.index("Jak"))

# 序列拼接
lt1 = ["Alice", "Bob", "Charlie"]
lt2 = ["Frank", "Grace"]
print(lt1 + lt2) # ['Alice', 'Bob', 'Charlie', 'Frank', 'Grace']
# 序列乘法
lt3 = lt2 * 2
print(lt3) # ['Frank', 'Grace', 'Frank', 'Grace']
# 统计序列中指定元素的数量
item_count = lt3.count("Frank")
print(item_count) # 2

# 遍历列表元素
# 方式一：
for name in names:
    print(name, end=",")
# Alice Bob Charlie David Emma Frank Grace Henry Ivy Jack
# 方式二：
for i in range(len(names)):
    print(names[i], end=",")
print()
# 方式三：
# i 表示索引，x 表示对应的元素
for i, x in enumerate(names):
    print(f"{i=},{x=}", end=";")
# i=0,x='Alice';i=1,x='Bob';i=2,x='Charlie'...