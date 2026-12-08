"""
创建一个字符串 获取 出现次数最多的字符
AAAABBBBCCCCCCC
[c] -> 7

AAAABBBBccc
['A','B'] --> 4
"""


str2 = "Some are born great, some achieve greatness, and some have greatness thrust upon 'em."

# for e in str2:
#     if e.isalpha():
#         print(e.upper())


str2=[ i.upper() for i in str2 if i.isalpha()]
print(str2)
print(''.join(str2))

# str2=str2.replace(' ','')
# str2=str2.upper()
# print(str2)


# str2="AAAAbbbbbbbCCCCCCC"
'''
0.将字符串全部转为大写
1.获取26个英文字母 ABCD...Z
2.让每一个字母与字符串的每一个字母进行比较
3.假设一个出现次数的最大值 max_count=0
4.通过max_count进行判断 是并列第一 还是创建新列表 存储最高的次数字母
'''
# 0.将字符串全部转为大写
# str2=str2.upper()
#1.定义变量 记录最大次数
max_count=0
#2.获取所有的大写字母
for i in range(65,91):
    #将数字转为字母
    e = chr(i)
    # todo 定义变量 记录当前字母出现的数量
    count=0
    # 遍历原始字符串 进行查看是否相同
    for o in str2:
        if e==o:
            count+=1

    # 与最高次数进行比较 count > max_count
    if count>max_count:
        list1=[e]
        max_count=count
    #   与最高次数进行比较 count > max_count
    elif count==max_count:
        list1.append(e)

print(list1,max_count)

print("---------------------------------")


str3="ABCABCABCDCD"
from collections import Counter

result = Counter(str3)
print(result)

r = result.most_common(1)[0]

m,n=r
print(m,n)












