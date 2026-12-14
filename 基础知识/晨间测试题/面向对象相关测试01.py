"""
@Author: 匿名用户
@Date: 2026/12/11 08:31
@Desc: 面向对象相关测试01
"""
from operator import and_

"""
1.
    class A:
        def eat(self):
            print("A的eat")
    class B(A):
        def eat(self):
            super().eat()
            print("B的eat")
    class C(A):
        def eat(self):
            print("C的eat")
            super().eat()

    class D(B, C):
        def eat(self):
            super().eat()
            print("D的eat")

    1.1如何查看一个类的方法解析顺序
        根据MRO循序查询，先找自身，在从左到右找父类
    1.2创建对象D 调用eat()方法 展示的结果是什么
    1.3如何突破mro 直接使用 A中的eat()

2.定义一个 BankAccount 类，有属性id(可以赋值也可以不赋值),私有属性 balance（初始余额为 0） ,提供存钱和取钱的方法，
  取钱时如果余额不足则打印提示信息。

3.创建一个图形类体系，展示多态特性：
要求：
- 基类 `Shape`：
  - 定义方法 `area()` 和 `perimeter()`，方法体用pass表示
  - 重写__str__() 返回 面积xx,周长xx
- 派生类： 重写父类的方法
  - `Rectangle`（矩形）：属性 `width`、`height`
     重写 str 展示 长 宽 面积 周长
  - `Circle`（圆形）：属性 `radius`
  重写 str 展示 半径 面积 周长
  - `Triangle`（三角形）：属性 `a`、`b`、`c`（三边长）三边满足三角形的要求才能赋值 否则将 a b c 的值赋值为-1
     重写 str 展示 三边 面积 周长
- 创建函数 `print_shape_info(shape)`，接收任何形状对象并打印其面积和周长
- 测试创建对象 传入print_shape_info 查看结果
"""


class A:
    def eat(self):
        print("A的eat")


class B(A):
    def eat(self):
        super().eat()
        print("B的eat")


class C(A):
    def eat(self):
        print("C的eat")
        super().eat()


class D(B, C):
    def eat(self):
        super().eat()
        print("D的eat")

# 1.1如何查看一个类的方法解析顺序
#         根据MRO循序查询，先找自身，在从左到右找父类
d = D()
# d.eat()
print(D.__mro__)
#     1.2创建对象D 调用eat()方法 展示的结果是什么
d = D()
# C的eat
# A的eat
# B的eat
# D的eat
#     1.3如何突破mro 直接使用 A中的eat()
# 直接使用类名去调用eat方法
A.eat(d)
print("分割线".center(50, "="))
# 2.定义一个 BankAccount 类，有属性id(可以赋值也可以不赋值),私有属性 balance（初始余额为 0） ,
# 提供存钱和取钱的方法，
#   取钱时如果余额不足则打印提示信息。
class BankAccount:
    def __init__(self, bid = None):
        self.bid = bid
        self.__balance = 0
    @property
    def balance(self):
        return self.__balance
    @balance.setter
    def balance(self, val):
        if self.__balance < 0:
            print("余额不足！")
            raise ValueError("余额不足！无法取钱。")
        self.__balance = val
    # 存钱
    def cun_balance(self, x):
        if x > 0:
            self.balance += x
        else:
            print("存钱金额不能小于0")
    # 取钱
    def qu_balance(self, x):
        if x > 0:
            self.balance -= x
        else:
            print("取钱金额不能小于0")

ba = BankAccount()
# ba.qu_balance(50)
ba.cun_balance(100)
print(ba.balance)
print("分割线".center(50, "="))

# 3.创建一个图形类体系，展示多态特性：
# 要求：
# - 基类 `Shape`：
#   - 定义方法 `area()` 和 `perimeter()`，方法体用pass表示
#   - 重写__str__() 返回 面积xx,周长xx
# - 派生类： 重写父类的方法
#   - `Rectangle`（矩形）：属性 `width`、`height`
#      重写 str 展示 长 宽 面积 周长
#   - `Circle`（圆形）：属性 `radius`
#   重写 str 展示 半径 面积 周长
#   - `Triangle`（三角形）：属性 `a`、`b`、`c`（三边长）三边满足三角形的要求才能赋值 否则将 a b c 的值赋值为-1
#      重写 str 展示 三边 面积 周长
# - 创建函数 `print_shape_info(shape)`，接收任何形状对象并打印其面积和周长
# - 测试创建对象 传入print_shape_info 查看结果

class Shape:
    def area(self):
        pass
    def perimeter(self):
        pass
    def __str__(self):
        return f"面积{self.area()},周长{self.perimeter()}"

class Rectangle(Shape):

    def __init__(self, height, width):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * (self.width + self.height)
    def __str__(self):
        return f"矩形的长{self.height} 宽{self.width} {super().__str__()}"

class Circle(Shape):
    PI = 3.1415
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return Circle.PI * self.radius ** 2
    def perimeter(self):
        return 2 * self.PI * self.radius
    def __str__(self):
        return f"圆的半径{self.radius} 面积{self.area()},周长{self.perimeter()}"

#  - `Triangle`（三角形）：属性 `a`、`b`、`c`（三边长）三边满足三角形的要求才能赋值 否则将 a b c 的值赋值为-1
# #      重写 str 展示 三边 面积 周长
# 任意两边之和大于第三边
#
class Triangle(Shape):
    def __init__(self, a, b, c):
        super().__setattr__("_locked", False)
        self.a = a
        self.b = b
        self.c = c
        super().__setattr__("_locked", True)
        if not self.is_hegui(a, b, c):
            raise ValueError("三边不构成三角形")
        # super().__setattr__()


    def __setattr__(self, key, value):
        if getattr(self, "_locked", True):
            print(f"{key=}，{value=}")
            if not self.is_hegui(self.a, self.b, self.c):
                raise ValueError("三边不构成三角形")
        super().__setattr__(key, value)

    @staticmethod
    def is_hegui(a, b, c):
        return a > 0 and b > 0 and 0 < c < a + b and\
            a + c > b and\
            b + c > a
    def re_sanbian(self):
        self.a = self.b = self.c = -1

    def area(self):
        pass

    def perimeter(self):
        pass

    def __str__(self):
        return super().__str__()

sanj = Triangle(4,5,6)
print(sanj.a, sanj.b, sanj.c)

