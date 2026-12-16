"""
命名空间: 容器 判断数据存在哪里
        内置命名空间: 解释器唯一
                    print  len  max  min  sum
        全局命名空间: 模块唯一
        局部命名空间: 执行函数

作用域: 确定使用范围
     内置 b:
     全局 g:
     嵌套 e:
     局部 l:
     资源的查找顺序: l>e>g>b
注意:
    Python 中只有模块（module），类（class）以及函数（def、lambda）才会引入新的作用域
"""

num=20
def func():
    n=30

print("----------------------------")
# todo 全局
a=10
b=20
c=30
d=40
print(f"A {a=}, {b=}, {c=}, {d=}")# 10 20 30 40
def func2():
    #todo 嵌套作用域
    a=100
    b=200
    c=300
    print(f"B {a=}, {b=}, {c=}, {d=}") #100 200 300 40

    def func3():
        #todo 局部作用域
        a=1000
        b=2000
        print(f"C {a=}, {b=}, {c=}, {d=}")#1000 2000 300 40
    #调用内部函数func3()
    func3()
    print(f"D {a=}, {b=}, {c=}, {d=}")##100 200 300 40

func2()
print(f"E {a=}, {b=}, {c=}, {d=}")# 10 20 30 40


print("--------------------------")

#    Python 中只有模块（module），类（class）以及函数（def、lambda）才会引入新的作用域

for i in range(5):
    print("Hello",i+1)


print(i)

age=19
if age>=18:
    num=30
else:
    height=1.78


print(f"num={num}")


