"""
1. 生成器获取指定数量个斐波那契数

2. 定义一个函数 使用send函数控制步长
   起始值 1
   步长 1


next() 1
next() 2
next() 3
生成器对象.send(2)   使用send 更改步长  2 会累加之前的步长
   6
   9

"""

def get_fb(count):
    a=1
    b=1
    counts=0
    while counts<count:
        yield a
        counts+=1
        a,b=b,a+b


for e in get_fb(5):
    print(e)

print("--------------------------")
'''
2. 定义一个函数 使用send函数控制步长
   起始值 1
   步长 1


next() 1
next() 2
next() 3
生成器对象.send(2)   使用send 更改步长  2 会累加之前的步长
   6
   9

'''


def walk():
    start=1
    step=1
    while True:
        v=yield start
        if v:
            step+=v
        start+=step


w = walk()

print(w.send(None))
print(w.send(None))
print(w.send(None))
print(w.send(2))
print(w.send(None))



