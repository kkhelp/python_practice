"""
1.定义一个函数 获取开平方的结果   定义一个装饰器实现将负数转为正数
2.背景：
    你有一个明星列表 list1，里面存了多个明星的信息（id、姓名、年龄）。
    你需要写一个函数 find_star(id)，它根据用户传入的 id，在列表中查找对应的明星信息。
    list1 = [
        {"id":1,"name":"yangmi","age":18},
        {"id":2,"name":"zhaoliying","age":18},
        {"id":3,"name":"liushishi","age":28},
        {"id":4,"name":"dilireba","age":38},
        {"id":5,"name":"gulinazha","age":48},
    ]

问题：
    如果在没有优化的情况下，每次调用 find_star，都要从头到尾遍历列表，效率较低。
    请设计一个装饰器 cache_decorator，对 find_star 进行增强，使得：

    当用户第一次查询某个 id 时，正常遍历列表并返回结果，同时把结果缓存起来。

    当用户再次查询同一个 id 时，不再遍历列表，而是直接从缓存中获取结果，并打印提示 "找到了用户，缓存命中了"。

    当用户查询的是第一次查找的 id 时，打印 "找到了用户，循环遍历找到了"，表示是通过遍历查找的。

要求：
    装饰器内部要维护一个字典 cache，用来存储已经查询过的 id 及其对应的明星信息。

    装饰器的内部函数 wrapper 要接收 *args, **kwargs，并根据第一个参数（即 id）判断是否在缓存中。

    如果缓存命中，直接返回结果；否则，调用原函数获取结果，存入缓存，再返回。

示例输入输出：
缓存中没有id 2数据 走列表查询
{'id': 2, 'name': 'zhaoliying', 'age': 18}
缓存中没有id 1数据 走列表查询
{'id': 1, 'name': 'yangmi', 'age': 18}
1 缓存命中了
{'id': 1, 'name': 'yangmi', 'age': 18}
缓存中没有id 9数据 走列表查询
没有此id:9的用户
"""

# 1.定义一个函数 获取开平方的结果   定义一个装饰器实现将负数转为正数


# 创建装饰器  实现将负数转为正数
''' 
def num_decorator(func):

    def inner(*args, **kwargs):

        num_value =abs(args[0])

        v= func(num_value)
        return v
    return inner


@num_decorator
def my_sqrt(num):
    return num**0.5

# num_decorator(add)

print(my_sqrt.__name__,"<------")
r1 = my_sqrt(-9) # inner(-9)

print("r1",r1)

print(abs(-9))
print(abs(-10))

'''

list1 = [
    {"id": 1, "name": "yangmi", "age": 18},
    {"id": 2, "name": "zhaoliying", "age": 18},
    {"id": 3, "name": "liushishi", "age": 28},
    {"id": 4, "name": "dilireba", "age": 38},
    {"id": 5, "name": "gulinazha", "age": 48},
]

'''
定义缓存的装饰器:
    1.第一次查询 走 find_star 并将查询的结果添加到缓存中
    2.第二次查询 要先看缓存内是否存在 如果存在 直接返回缓存中的数据
               缓存没有再去执行 find_star
    缓存数据结构的考虑: [ {"id": 4, "name": "dilireba", "age": 38},{"id": 5, "name": "gulinazha", "age": 48}] () 集合{} 字典{}
                     {1:{"id": 1, "name": "yangmi", "age": 18},4:{"id": 4, "name": "dilireba", "age": 38}}
'''


def cache_decorator(func):
    cache = {}  # 缓存字典 字典判断id是否存在 效率更高

    def inner(*args, **kwargs):
        # 获取id
        id = args[0]
        # 判断id是否在缓存中出现过  出现过 直接返回缓存字典的数据
        if id in cache:
            print(f"{id} 缓存命中了")
            return cache[id]
        # 没有出现过 则调用 find_star()进行查询
        else:
            # 调用find_star() 存在指定id的数据 则存储到缓存字典内
            star = func(id)
            if star:
                print(f"缓存中没有id {id}数据 走列表查询")
                cache[id] = star
                return star
            # 调用find_star() 不存在指定id的数据进行提示
            else:
                print(f"查无此id为{id}的明星")
    return inner


# 你需要写一个函数 find_star(id)，它根据用户传入的 id，在列表中查找对应的明星信息
@cache_decorator
def find_star(id):
    for e in list1:
        if e['id'] == id:
            return e


print(find_star(3))
print(find_star(2))
print(find_star(1))
print(find_star(1))
print(find_star(2))
print(find_star(3))
print(find_star(4))
print(find_star(40))

# d1 = {1:{"id": 1, "name": "yangmi", "age": 18},4:{"id": 4, "name": "dilireba", "age": 38}}
#
# print(1 in d1)
