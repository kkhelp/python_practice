"""
@Author: 匿名用户
@Date: 2026/12/5 8:25
@Desc: 列表list
官方文档地址：
https://docs.python.org/zh-cn/3.13/tutorial/datastructures.html#more-on-lists
特点：
    元素可变；
    有序，依据元素添加顺序排序
    元素不唯一可重复
    有索引，可通过索引访问元素
    元素可以是不同的类型
"""
"""
# 创建列表
print("--------创建元素-----------")
# 使用 [] 创建列表
lt1 = [1,2,5,88,9]
print(lt1)
# 使用list()创建列表
lt2 = list("Python")
lt3 = list(range(10))
print(lt2, lt3)
# 使用推导创建列表 [表达式 for x in 可迭代容器 [过滤条件]]
lt4 = [n for n in range(10) if n % 2 == 0]
print(lt4)

# 添加元素
print("--------添加元素-----------")
# 在末尾添加元素
lt2.append("hello")
print(lt2)
# 在指定下标位置添加元素
lt2.insert(0, "你")
print(lt2)

# 删除元素
print("--------删除元素-----------")
# 默认删除下标-1的元素，即末尾元素
lt2.pop()
print(lt2)
# 删除指定下标的元素
lt2.pop(1)
print(lt2)
# 移除第一个匹配的元素
lt2.remove("你")
print(lt2)
# 清空列表，删除所有怨元素
# lt2.clear()
# del 语句删除
del lt2[0]
print(lt2)
"""


"""
列表list 练习
"""
from random import randint
# import custom_defs
# 冒泡排序
def bubble_sort(lt):
    l = len(lt)
    if l < 2: return
    num = 0
    flag = True
    for i in range(l - 1):
        for j in range(l - i - 1):
            num += 1
            if lt[j] > lt[j + 1]:
                lt[j], lt[j + 1] = lt[j + 1], lt[j]
                flag = False
        if flag: break
    print(f"本次循环次数：{num}")

# s_lt1 = [randint(1, 100) for n in range(10)]
# # s_lt1 = [n for n in range(10)]
# # s_lt1 =
# print(s_lt1, " 排序前")
# bubble_sort(s_lt1)
# print(s_lt1, " 排序后")

# print(help(list)) # 没有返回值 None
import inspect
import pydoc
# print(list.__doc__)
# print(inspect.getdoc(list))
# text = pydoc.render_doc(list)
# print(text)
# pydoc.plain() 去掉格式化字符
# pydoc.render_doc() 获取帮组文本字符串
# with open("list help.txt", "w", encoding="utf-8") as f:
#     # f.write(list.__doc__)
#     f.write(pydoc.plain(pydoc.render_doc(list)))

# dict1 = { "name": "张三", "age": 18 }
# print("name" in dict1)

# lll = [
#     { "name": "张三", "age": 18},
#     { "name": "李四", "age": 18},
#     { "name": "王五", "age": 18},
#     { "name": "赵六", "age": 18},
#     { "name": "孙七", "age": 18},
# ]
# lt1 = map(lambda x: x["name"], lll)
# print(list(lt1))

# lt = [1,2,3,4,5,6,7,8,9,10]
# lt2 = ["zhangsan", "lisi", "wangwu"]
# # lt3 = zip(lt, lt2)
# lt3 = zip(lt2, lt)
# print(list(lt3))

"""
创建：列表推导式
[表达式 for x in 可迭代容器 [过滤条件]]
append(val) 列表末尾插入
insert(idx, val) 列表指定索引插入元素
extend(iterable) iterable中的元素依次插入列表末尾
pop() 删除末尾元素
pop(idx) 删除指定索引元素
remove(val) 列表删除指定元素
del list[idx] del语句删除
clear() 删除所有元素
"""

