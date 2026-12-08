"""

"""


list1=[1,2,3]
print("list1",list1,id(list1))
list2=[4,5,6]
# list1=list1+list2 # 产生新的空间记录加法后的结果

# todo += 不会额外空间 在原有的地址上 进行更新
list1+=list2 #  list1=list1+list2
print("list1",list1,id(list1))

print("--------------")
# 元组 不可变
t1=(1,2,3)
print("t1",t1,id(t1))
t2=(4,5,6)
# t1=t1+t2
t1+=t2
print("t1",t1,id(t1))

