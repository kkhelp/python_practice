"""
@Author:志哥
@Date:2026/12/5 10:47
@Desc:
"""

l1=[11,22,33,44,55,66]

'''
增加操作;

'''
print("--------增加--------")
print("l1",l1)

l1.append(99)
print("l1",l1)

l1.insert(1,"安琪拉")
print("l1",l1)

print("--------删除--------")
print("l1",l1)
# 删除指定下标的值
# del l1[0]
# del l1[0:3]

# l1.pop() # 默认删除最后一个元素
l1.pop(1) # 删除指定下标的元素

print("l1",l1)
print("--------修改--------")
print("l1",l1)
# l1[0]=99

# l1[0:3]="AA"
l1[0:3]=['吴亦凡','李易峰','坤坤']

print("l1",l1)

print("--------查询--------")

print("l1",l1)
print("l1[0]",l1[0])
print("l1[:-1]",l1[:-1])


print("--------排序--------------")

l2=[55,44,22,11,33]

print("l2",l2)
# l2.sort() # 原地修改
# l2.sort(reverse=True) # 倒序
# newlist=sorted(l2) # 返回排序后的结果
# print("newlist",newlist)
print("l2",l2)


print("----------------zip--------------------")
list1=[1,2,3]
list2=["李白",'杜甫','王安石']


# for i in range(len(list1)):
#     print(list1[i],list2[i])

result = zip(list1,list2)
# zip
# print("result",result) # <zip object at 0x000002214E14BFC0>

# for i,j in result:
#     print(i,j)
#
# print("-----")
# for i,j in result:
#     print(i,j)

# m,n=zip(*result)
# print(m,n)


print("----------------反转--------------------")
list6=[11,33,22]


print("list6",list6)
list6.reverse()
print("list6",list6)
# 清空
list6.clear()

print("list6",list6)


















