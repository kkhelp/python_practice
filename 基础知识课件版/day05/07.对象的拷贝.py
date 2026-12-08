"""
浅拷贝(复制):只拷贝外层
深拷贝(复制): 每一层都复制
"""

import copy

print("-----------浅拷贝-------------")
list1=[10,20,30,40]

print(list1,id(list1))

list2 = copy.copy(list1)
print(list2,id(list2))

list3=list1[:]
print(list3,id(list3))
print("-----------深拷贝-------------")

# 嵌套列表
list1=[10,20,30,[11,22,33]]
print("list1",list1,id(list1),"嵌套列表地址:",id(list1[3]))


# list2=copy.copy(list1)
list2=copy.deepcopy(list1)


print("list2",list2,id(list2),"嵌套列表:",id(list2[3]))
# 修改了list1嵌套列表中的第一个数据 为 66
list1[3][0]=66
print("list1",list1,id(list1))
print("list2",list2,id(list2))






