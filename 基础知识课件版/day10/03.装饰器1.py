"""
装饰器: 作用: 在不修改函数的前提下 完成对函数的功能增强
语法结构: 本质是闭包
        1.有函数嵌套 外层函数接收要装饰的函数对象
        2.有内部函数使用外部函数变量
        3.外部函数返回内部函数对象
开闭原则:
    开:对功能的拓展是开放的
    闭:对原码的修改是关闭的
装饰器的使用:
    1.将被装饰的函数作为参数传递给装饰器
    2.简化使用
      在要装饰的函数上@装饰器名

"""
import time

''' 
# 装饰器的功能引入
def add(a,b):
    time.sleep(3)
    return a+b

start=time.time()
r1 = add(3,5)
end=time.time()


print("r1",r1,"耗时:",end-start)



print("----------------------")
def sub(a,b):
    time.sleep(5)
    return a-b


start=time.time()
r2 = sub(9,6)
end=time.time()
print("r2",r2,"耗时:",end-start)
'''
#todo 装饰器的定义

def time_decorator(func):
    print("装饰器执行了")
    def wrapper(a,b):
        #函数调用前  进行功能增强
        start=time.time()
        print("开始执行:",start)
        v=func(a, b)
        end=time.time()
        #函数调用后  进行功能增强
        print("耗时:",end-start)
        return v

    return wrapper




@time_decorator
def add(a,b):
    time.sleep(3)
    return a+b
'''
1.@装饰器名 就会开始进行装饰 返回内部的函数对象
2.要装饰的函数名指向内部的函数对象
3.函数名(参数) 进行调用时 本质在执行内部的函数对象

add  ---> add()
     ---> wrapper()

'''
print(add.__name__)

r1 = add(9,6)


#
print("r1",r1)

''' 
# 1.将被装饰的函数作为参数传递给装饰器 func:add
# 返回的是内部函数对象 wrapper
inner = time_decorator(add)
print(inner,inner.__name__)
# 执行内部函数wrapper
result = inner(3,6)
print("result",result)
'''

print("--------------------------")

@time_decorator
def sub(a,b):
    time.sleep(5)
    return a-b

print(sub.__name__)

r2=sub(10,3)

print("r2",r2)