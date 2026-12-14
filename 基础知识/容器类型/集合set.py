"""
@Author: 匿名用户
@Date: 2026/12/5 16:38
@Desc: 集合set
集合的特点：
    无序
    可变
    元素不可重复
    没有索引
"""
# 容器的通用操作:
# - 检查元素x是否为容器中的成员：x in container
# - 获取容器的长度：len(container)
# - 遍历容器：for x in container:
# - 容器：找最大值max(container)、最小值min(container)
# - 容器元素求累加和：sum(container) `要求元素是数值类型`


# 创建集合
# set1 = { 1,5,9,6 }
# set2 = set("hello")
# set3 = { n ** 2 for n in range(10) }
# print(set1, set2, set3)

# 集合添加元素
# set1.add(5) # 集合不可重复，结果展示无法添加
# print(set1, "set1.add(5)")
# set1.add(100)
# print(set1, "set1.add(100)")

# print(help('set'))
# print(help('dict'))
# print(help('str'))

# set1 = {10, 20, 30}
# print(set1.union([40, 50]))
# print(set1.union("abc"))
# print(set1.union((1,2,3)))
# print(set1.union({"name": "张三"})) # 只会添加key
# print(set1.union([40, 50], "abc", (1,2,3), {"name": "张三"}))
