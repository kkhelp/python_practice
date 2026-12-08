"""
容器: 数据的容器
      存储数据 也可以对数据进行操作: 增删改查
      可变:
      有序:
      唯一:

列表:
    列表的特点:
        可变:原地修改(地址值不变)
        有序:有下标|索引(按照添加顺序展示)
        不唯一:元素可以重复
    创建列表:
        []
        list()
        列表推导式: [表达式  for 变量 in 可迭代对象 [筛选条件]]
                  [筛选条件]:可以写也可以不写

"""

print("-------------创建列表--------------------")
l1 = [1, 2, 3, 4]
print("l1", l1,l1[0])
l2 = [1, "A", 2, True, 3, 6.28]
print("l2", l2)
l3 = ["安琪拉", "米莱迪", '妲己', '安琪拉']
print("l3", l3)

l4 = list("Hello")
print("l4", l4)
l5 = list(range(1, 10, 2))
print("l5", l5)

l6 = [x for x in range(1, 21) if x % 2 == 0]
print("l6", l6)

#
# l6=[]
# print("l6",l6,id(l6))
# for i in range(1,21):
#     if i %2==0:
#         l6.append(i)
#
# print("l6",l6,id(l6))


l7 = [i + 3 for i in range(10)]
print("l7", l7)

list1 = [1, 2, 3]
list2 = [4, 5, 6]
# 嵌套循环 遍历了两个列表
l8 = [[i, j] for i in list1 for j in list2]
print("l8", l8)
l9 = [i + j for i in list1 for j in list2]
print("l9", l9)
