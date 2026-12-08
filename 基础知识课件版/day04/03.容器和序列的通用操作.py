"""
列表 既是容器 又有下标

"""

'''
容器的通用操作:
- 检查元素x是否为容器中的成员：x in container
- 获取容器的长度：len(container)
- 遍历容器：for x in container: 
- 容器：找最大值max(container)、最小值min(container)
- 容器元素求累加和：sum(container) `要求元素是数值类型`

'''
l1=[1,2,3,4,5,6,7,9]
print("l1",l1)
print('in',2 in l1)
print('len',len(l1))
print("max",max(l1))
print("min",min(l1))
print("sum",sum(l1))


'''
序列的通用操作:
- 根据索引方式访问序列的元素：例如sequence[0]
- 通过切片方式访问序列的元素：例如sequence[1:3]
  - [ start : end ]，步长为1，复制[start, end)范围的元素。start缺省表示从0开始，end缺省表示到末尾。
  - [start ::  step]，start是起始下标。步长为step的绝对值。step为正数，表示正序，start缺省表示从0开始。step为负数，表示倒序，start缺省表示从末尾开始。
- 获取元素x的索引：sequence.index(x)
- 序列拼接相加：sequence1 + sequence2
- 序列乘法：sequence1 * n
- 元素x数量统计：sequence.count(x)
- 遍历列表元素：x代表元素，i代表元素索引，sequence代表序列
  - for x in sequence
  - for i in range(len(sequence))
  - for i,x in enumerate(sequence)
'''
print("------------序列的通用操作-------------")
#   0  1   2  3  4  5
l2=[11,22,33,44,55,66]
#   -6 -5 -4 -3 -2 -1

print("l2[1]",l2[1])
print("l2[-1]",l2[-1])

'''
切片: 列表名[start:stop:step]
     注意:
        1.start stop  step 都可以省略
        2.[start:] 从指定下标开始到最后 步长默认为1
        3.[start:stop] [start,stop) 步长默认为1
        4.[:stop] 从下标0开始到指定结束 [start,stop)
'''
print("l2",l2,id(l2))
# r = l2[::] # 对列表复制
r = l2[:]
print("r",r,id(r))
print("l2[1:]",l2[1:])
print("l2[1:4]",l2[1:4])
print("l2[:4]",l2[:4])
print("l2[0:4:2]",l2[0:4:2])
print("l2[::-1]",l2[::-1])
print("l2[5:1:-2]",l2[5:1:-2])

print("------------------")

l3=['李易峰',"蔡旭坤",'罗志祥','吴亦凡','李易峰']
l4=['安琪拉',"米莱迪"]

print("l3",l3)
# 第一次出现的下标
print(l3.index("李易峰"))
# 指定元素出现的数量
print(l3.count('李易峰'))
# 序列加法
print(l3+l4) # ['李易峰', '蔡旭坤', '罗志祥', '吴亦凡', '李易峰', '安琪拉', '米莱迪']
# 序列乘法
print(l3*3)

print("------------ 下标 遍历1--------------")
   # 0        1       2        3
l4=['李易峰',"蔡旭坤",'罗志祥','吴亦凡']

for i in range(len(l4)):
    print(f"下标是:{i},元素是:{l4[i]}")


print("------------ 直接 遍历--------------")

for i in l4:
    print(i)


print("------------ 获取下标和元素--------------")


for index,value in enumerate(l4):
    print(index,value)






#
# m,n=(1,2)
# print(m,n)

















