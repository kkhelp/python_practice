"""
生成器: 简化版的迭代器
      语法:标准函数,函数内有yied
      注意:
         1.当函数执行到 yied 时会暂停  将yied后面的内容 返回
         2.生成器 是生成器 是迭代器 是可迭代对象
         3.当没有yild时会抛出异常  StopIteration
         4.最后写return "王昭君 yyds" 会将return 后面的值 作为StopIteration的异常信息
         5.生成器对象.__next__()  next(生成器对象)

"""
from collections.abc import Iterator, Iterable, Generator


def func1():
    print("AAAA")
    yield "安琪拉"
    print("BBBB")
    yield "米莱迪"
    print("CCCC")
    yield "妲己"
    print("DDDD")
    return "王昭君 yyds"


# 调用生成器函数 返回生成器对象
f = func1()
print(f,type(f))

print(f.__next__(),"<----")
print(f.__next__(),"<----")
# print(f.__next__(),"<----")
print(next(f),"<========")
# print(next(f),"<========")




''' 
#判断生成器是否是 生成器 可迭代对象 迭代器
print("迭代器",isinstance(f,Iterator))
print("可迭代对象",isinstance(f,Iterable))
print("生成器对象",isinstance(f,Generator))
'''

print("-------------生成器案例-----------------")
# todo 列表倒序


def revers_list(l):
    index=len(l)-1

    while index>=0:
        yield l[index]
        index-=1


r1 = revers_list([1,2,3,4,5])

print(list(r1))
# for e in r1:
#     print(e)

# print(r1.__next__())
# print(r1.__next__())
# print(r1.__next__())
# print(r1.__next__())
# print(r1.__next__())
# print(r1.__next__())

# todo 获取指定数量个奇数



def get_odd_count(count):
    start=1
    c=0 # 统计产生的奇数数量
    while c<count:
        yield start
        c+=1
        start+=2

g = get_odd_count(5)

for e in g:
    print(e)
