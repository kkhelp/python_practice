"""
匿名函数:没有名字的函数
    作用: 简化函数的声明
    语法: lambda 参数列表: 函数体
    注意:
       1.简化了函数声明关键字 def 函数名  函数体中的 return
       2.函数体只有一行代码 推荐使用 匿名函数

    场景:
        1.作为自定义函数参数
        2.作为内建函数参数
        3.作为标准库函数参数
        4.作为函数的返回值
"""

print("----------函数参数的基本语法--------------")


def add(a, b):
    return a + b


v1 = add

print(v1(3, 7))


def sub(x, y):
    return x - y


v2 = lambda x, y: x - y

print(v2(10, 7))

print("----------作为自定义函数参数--------------")


def sub1(x, y):
    return x - y


def operator(a, b, func):
    return func(a, b)


r1 = operator(10, 2, sub1)
print("r1 ", r1)

r2 = operator(10, 2, lambda x, y: x * y)
print("r2 ", r2)

r3 = operator(10, 4, lambda m, n: m // n)
print("r3 ", r3)

print("----------作为内建函数参数--------------")
'''
max
min
len
sum

sorted():排序
filter():过滤
map():映射关系
'''

list1 = [33, 22, 55, 44, 11]
print(list1)
# new_list = sorted(list1)
new_list = sorted(list1, reverse=True)
print("new_list", new_list)

print("------filter---------")


def f1(x):
    # print(x,"<-----")
    return x % 2 == 0  # 保留函数结果是True的值 过滤掉是False的值


# f_result = filter(f1,list1)
# f_result = filter(lambda x:x%2==0,list1)
f_result = filter(lambda x: x % 2 != 0, list1)

# filter
print("f_result", list(f_result))

print("------map---------")

list1 = [33, 22, 55, 44, 11]


def f2(x):
    # return x+10
    return x * 10

# m_result = map(f2,list1)
m_result = map(lambda x: x * 20, list1)
# map
print("m_result", list(m_result))

print("-------------------------------")

info=[
    {"name":"张三","age":20,"score":99.1},
    {"name":"李四","age":22,"score":99.3},
    {"name":"王五","age":20,"score":99.2},
    {"name":"赵六","age":23,"score":99.5},
    {"name":"陈一","age":22,"score":99.4}
]

for e in info:
    print("排序前->",e)

# todo 排序
# 按照年龄排序
# new_l=sorted(info,key=lambda x:x['age'])
# new_l=sorted(info,key=lambda x:x['age'],reverse=True)
# new_l=sorted(info,key=lambda x:x['score'],reverse=True)
# 首先按照年龄从小到大 如果年龄一致按照分数从小到大
# new_l=sorted(info,key=lambda x:(x['age'],x['score']))

# 首先按照年龄从大到小 如果年龄一致按照分数从大到小
# new_l=sorted(info,key=lambda x:(x['age'],x['score']),reverse=True)
# 首先按照年龄 升序  如果年龄一致 按照分数 倒序
new_l=sorted(info,key=lambda x:(x['age'],-x['score']))



for e in new_l:
    print("排序后==>",e)

print("--------")
info2=[
    {"name":"张三","age":20,"score":99.1},
    {"name":"李四","age":22,"score":99.3},
    {"name":"王五","age":20,"score":99.2},
    {"name":"赵六","age":23,"score":99.5},
    {"name":"陈一","age":22,"score":99.4}
]

# 年龄>=22的数据

f_result = filter(lambda x:x['age']>=22,info2)
print("f_result", list(f_result))

# 获取年龄+22的结果
m_result=map(lambda x:x['age']+10,info2)
print("m_result", list(m_result))

m_result=map(lambda x:x['name'],info2)
print("m_result", list(m_result))




