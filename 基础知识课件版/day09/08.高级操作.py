"""
defaultdict: 解决普通字典 `dict` 访问不存在的键时报 `KeyError` 的问题，可指定键的默认值类型。
defaultdict(数据类型)
"""
from collections import defaultdict, Counter

#
# d1={}
# print(d1['a'])

d1=defaultdict(int)
print(d1)
d1['a']
print(d1)
# d2=defaultdict(float)
d2=defaultdict(list)
print(d2)
d2['a']
print(d2)

str1='nice to meet you marry'

str1=str1.replace(' ','')
print(str1)# nicetomeetyoubob

d2=defaultdict(int)
print(d2)
for i in str1:
    d2[i]=d2[i]+1
print(d2)

def f1(x):
    print(x,"<----")
    return d2.get(x)


# r2 = max(d2,key=f1)
# r2 = max(d2,key=lambda x:d2.get(x))
# 函数引用
r2 = max(d2,key=d2.get)
print(r2,d2[r2])


"""
Counter():计数
"""
print(str1)
result = Counter(str1)
print("result",result)

print(result.most_common(1))



list1=[11,22,33,44,11,22]

r3 = Counter(list1)
print("r3",r3)
# 更新
r3.update([11,22,33])
print("r3",r3)
# elements() 按照频次进行展示
for element in r3.elements():
    print(element)
