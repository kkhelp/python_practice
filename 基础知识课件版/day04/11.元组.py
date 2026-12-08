"""
元组:
    有序
    不可变
    可以重复

创建元组:
    ()
    tuple()
    注意:
       1.如果() 只有一个元素 需要添加 ,
       2.没有元组推导式
"""

print("--------创建元组---------")
t1=(1,2,3,3,3)
print(t1[0])
print(t1,type(t1))
# t1[0]=99

t2 = tuple("hello")
print(t2,type(t2))
t3=tuple([1,2,3,4])
print(t3,type(t3))

t4=tuple(range(10))
print(t4,type(t4))

print("----问题")

t5=(1,)
print(t5,type(t5))
# t6=(i for i in range(5)) # todo 生成器推导式
# print(t6,type(t6))

print("-------------容器的通用操作----")
t6=(1,2,3,4,5,6,7)
print(1 in t6)
print(len(t6))
print(max(t6))
print(min(t6))
print(sum(t6))
print("-------------序列的通用操作----")
print(t6[0])
print(t6[-1])
print(t6[3:6])
print(t6[::-1])

print((1,2,3)+(5,6,7))
print(t6*2) # (1, 2, 3, 4, 5, 6, 7, 1, 2, 3, 4, 5, 6, 7)

t7=(1,1,1,2,3,4,5,6,7)

print(t7.count(1))
print(t7.index(1))

print("--------------遍历---------------------")

for index in range(len(t7)):
    print(t7[index])

print("--------------遍历---------------------")
for i in t7:
    print(i)

print("--------------遍历---------------------")

for i,v in enumerate(t7):
    print(i,v)













