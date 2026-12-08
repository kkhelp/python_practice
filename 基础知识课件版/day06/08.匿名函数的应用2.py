"""
@Author:志哥
@Date:2026/12/8 14:31
@Desc:
"""
print("-------------作为标准库函数参数--------------")
'''
functools.reduce 按照指定的规则对数据进行简化
heapq.nlargest 最大的n个
heapq.nsmallest 最小的n个

'''
from functools import reduce

list1 = [10, 30, 20, 50, 40]

# r_result  =reduce(lambda x,y:x+y,list1)
# 100是一个初始值
# r_result  =reduce(lambda x,y:x+y,list1,100)
r_result = reduce(lambda x, y: x if x > y else y, list1)
print("r_result=", r_result)

from heapq import nlargest,nsmallest

lagre_result = nlargest(2,list1)
print("lagre_result=", lagre_result)

small_result = nsmallest(2,list1)
print("small_result=", small_result)

info2=[
    {"name":"张三","age":20,"score":99.1},
    {"name":"李四","age":22,"score":99.3},
    {"name":"王五","age":20,"score":99.2},
    {"name":"赵六","age":23,"score":99.5},
    {"name":"陈一","age":22,"score":99.4}
]
lagre_result = nlargest(2,info2,key=lambda x:x["score"])
print("lagre_result=", lagre_result)

print("-------------------作为函数的返回值-------------------------")

def add(x,y):
    return x+y

def operator(o):
    match o:
        case "+":
            return add
        case "-":
            return lambda x,y: x-y

        case "*":
            return lambda x,y: x*y
        case "/":
            return lambda x,y: x/y

o=operator("+")
r1=o(10,20)
print("r1=", r1)


o2 = operator("*")

r2 = o2(10,30)
print("r2=", r2)




