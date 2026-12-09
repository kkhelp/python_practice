class A:
    def func(self):
        print("A的func")

class B(A):
    def func(self):
        print("B的func")
        super().func()

class C(A):
    def func(self):
        print("C的func")
        super().func()

class D(B, C):
    def func(self):
        print("D的func")
        super().func()

d=D()
# d.func()
# 突破mro 直接调用 指定类中的方法
# A.func(d)
C.func(d)