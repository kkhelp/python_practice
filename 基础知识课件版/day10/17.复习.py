"""



一.装饰器: 作用: 在不修改函数的前提下 完成对函数的功能增强
    语法结构: 本质是闭包
            1.有函数嵌套 外层函数接收要装饰的函数对象
            2.有内部函数使用外部函数变量
            3.外部函数返回内部函数对象
            def outer(func):
               def inner(*agrs,**args):
                   函数调用前 功能增强
                   v=func(*agrs,**args)
                   函数调用后 功能增强
                   return v
               return inner

    开闭原则:
        开:对功能的拓展是开放的
        闭:对原码的修改是关闭的
    装饰器的使用:
        1.将被装饰的函数作为参数传递给装饰器
        2.简化使用
          在要装饰的函数上@装饰器名
    多层装饰器: 一个函数想要装饰多个功能
       装饰顺序: 由内向外
       执行顺序: 由外向内

    带参数的装饰器 可以使用装饰器传递数据
       注意: 带参数的装饰器 进行装饰后 会执行两层函数 最终返回的是最内部的函数对象

    类装饰器: 统计函数的执行时间
        1.将装饰的函数作为参数传递给__init__
        2.使用__call__ 完成功能增强

二.迭代器（Iterator）: 是Python中实现了**迭代器协议**的对象，
                 作用:它提供了一个统一的方式来逐个访问容器中的元素，而不需要了解容器的内部结构。

    迭代器协议:
            __iter__():返回迭代器对象自身
            __next__():返回下一个元素，没有元素时抛出 `StopIteration`

    可迭代对象: 实现了 `__iter__()` 方法的对象，该方法返回一个迭代器
    Iterable:可迭代对象
    Iterator:迭代器

    语法糖: 写法简化 原理不变
    内置方法代替__iter__,__next__()
        iter()
        next()
    迭代器特点:
        1.惰性求值
        2.单向不可逆
        3.一次消费
        4.只存储当前元素和状态，不存储所有元素

三.生成器: 简化版的迭代器
      语法:标准函数,函数内有yied
      send(): 生成器.send(值) 给生成器传一个值，再让它执行到下一个 `yield` 并拿值 (会赋值给当前暂停的 `yield` 表达式本身)
      注意:
         1.当函数执行到 yied 时会暂停  将yied后面的内容 返回
         2.生成器 是生成器 是迭代器 是可迭代对象
         3.当没有yild时会抛出异常  StopIteration
         4.最后写return "王昭君 yyds" 会将return 后面的值 作为StopIteration的异常信息
         5.生成器对象.__next__()  next(生成器对象)
         6.生成器对象.send(None) 等同于 5
         7.生成器刚刚启动时 如果使用生成器对象.send(None) 必须发送None值
         8.生成器推导式 (表达式 for 变量 in 可迭代对象 筛选条件)

四.global: 声明变量是全局的
   nonlocal: 非局部 声明变量是嵌套的

注意:
   1.模块  类 函数 会产生独立的作用域
"""
from collections.abc import Iterable, Iterator, Generator

l1 = [i  for i in range(10) if i%2==0]
print(l1)

l2 = (i  for i in range(10) if i%2==0)

print(l2)
print("---生成器----")
print("生成器",isinstance(l2,Iterable))
print("生成器",isinstance(l2,Iterator))
print("生成器",isinstance(l2,Generator))
print("---迭代器----")
it = l1.__iter__()

print("迭代器",isinstance(it,Iterable))
print("迭代器",isinstance(it,Iterator))
print("迭代器",isinstance(it,Generator))

print("---可迭代对象----")

print("可迭代对象",isinstance(l1,Iterable))
print("可迭代对象",isinstance(l1,Iterator))
print("可迭代对象",isinstance(l1,Generator))

