"""
mro:方法的解析顺序
   先找自己
   多继承的父亲 从左向右进行查找
   最后找祖师爷
"""
# 定义父类
class A:
    def show_one(self):
        print("A的show_one")
    def show_two(self):
        print("A的show_two")
    def show_three(self):
        print("A的show_three")
    def show_four(self):
        print("A的show_four")

# 定义父类
class B(A):
    def show_one(self):
        print("B")
    def show_two(self):
        print("B的show_two")
    def show_three(self):
        print("B的show_three")
        super().show_three()
    def show_four(self):
        print("B的show_four")
        super().show_four()

# 定义父类
class C(A):
    def show_one(self):
        print("C的show_one")
    def show_two(self):
        print("C的show_two")
    def show_three(self):
        print("C的show_three")
    def show_four(self):
        print("C的show_four")
        super().show_four()


# 定义子类
class D(B,C):
    def show_one(self):
        print("D的show_one")
    def show_two(self):
        print("D的show_two")
        super().show_two()
    def show_three(self):
        print("D的show_three")
        super().show_three()
    def show_four(self):
        print("D的show_four")
        super().show_four()

# 测试
d = D()
print("查看D类的mro：")
print(D.mro())
print()
print("调用show_one方法".center(50, "-"))
d.show_one()
print("调用show_two方法".center(50, "-"))
d.show_two()
print("调用show_three方法".center(50, "-"))
d.show_three()
print("调用show_four方法".center(50, "-"))
d.show_four()