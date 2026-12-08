"""
冒泡排序
"""

l1 = [77, 66, 55, 44, 33, 22, 11]

print("排序前:", l1)

# 排序
# 确定排序的次数 -1: 一个含有n个元素的列表 最多经过n-1次即可有序
for i in range(len(l1) - 1):
    # 对列表进行遍历获取每一个值 如果前一个值>后一个值 则进行俩数的位置交换
    # todo -1: 防止下标越界
    # todo -i: 专注于 无序部分
    for j in range(len(l1) - 1 - i):
        if l1[j] > l1[j + 1]:
            l1[j], l1[j + 1] = l1[j + 1], l1[j]

    print("--排序中", l1)

print("排序后:", l1)

print("----------------")

l1 = [11, 22, 33, 77, 66, 55, 44, ]
print("排序前:", l1)

for i in range(len(l1)-1):
    # todo 假设此次排序数组已经有序
    flag=True
    for j in range(len(l1)-1):
        if l1[j] > l1[j+1]:
            l1[j], l1[j+1] = l1[j+1], l1[j]
            # 一旦有前一个>后一个数据的情况产生 则列表无序 假设失败
            flag=False

    if flag:
        # 如果flag为True 则代表 没有前一个>后一个数据的情况产生  则 列表有序 终止排序
        break

    print("---排序中",l1)







print("排序后:", l1)

