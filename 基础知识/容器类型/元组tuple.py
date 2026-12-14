"""
@Author: 匿名用户
@Date: 2026/12/5 16:18
@Desc: 元组tuple
容器通用方法：
len() 获取容器长度
min() max() 获取容器最小值和最大值
x in container 判断元素x是否在容器中，返回布尔值
for x in container 遍历容器中的元素
sum() 获取容器元素的累加和 仅全数值元素

序列通用方法：
contains(idx) 根据索引访问元素
contains(start, stop, step) 通过切片访问元素，返回一个新序列
tuple(0, 3, 2) 从索引0开始到索引2（不包含索引3），每隔两个元素再取
contains.index(x) 获取元素x的索引
for x in contains
for x in range(0, len(contains)):
    contains[x]
for k,v in enumerate
"""

# tuple1 = tuple((n for n in range(10)))
# print(tuple1)
# print(tuple1[0])

t1 = tuple(n for n in range(1, 10))
print(t1)
print(f"{len(t1)=},{min(t1)=},{max(t1)=},{1 in t1=}")

