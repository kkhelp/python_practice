"""
生成器: 简化版的迭代器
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
"""


def func1():
    print("AAAAA")
    v1 = yield "安琪拉"
    print(f"BBBBB {v1=}")
    v2 = yield "妲己"
    print(f"CCCCCC{v2=}")
    v3 = yield "李白"
    print(f"DDDD{v3=}")


f = func1()
print(f)
print(f.send(None))
print(f.send(3))
print(f.send(6))
print(f.send(9))