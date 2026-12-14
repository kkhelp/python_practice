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


'''
    1.1如何查看一个类的方法解析顺序
    1.2创建对象D 调用eat()方法 展示的结果是什么
    1.3如何突破mro 直接使用 A中的eat()
'''

print(D.__mro__)
print(D.mro())
d = D()
d.eat()
print("----")
A.eat(d)


class MM:
    pass


m = MM()
A.eat(m)
A.eat("安琪拉")

print(A.__dict__)
print("-------------------------------------")
'''
2.定义一个 BankAccount 类，有属性id(可以赋值也可以不赋值),私有属性 balance（初始余额为 0） ,提供存钱和取钱的方法，
         取钱时如果余额不足则打印提示信息。
'''


class BankAccount:

    def __init__(self, id="001"):
        self.__balance = 0
        self.id = id

    def savemoney(self, money):
        """
        存钱的方法
        :param money: 要存入的钱
        :return:
        """
        self.__balance += money

    def withdraw(self, money):
        """
        取钱的方法
        :param money:取钱的金额
        :return:
        """
        if money > self.__balance:
            print("您的余额不足,不能取当前钱数")

        else:
            self.__balance -= money

    def __str__(self):
        return f"账户:{self.id},余额:{self.__balance}元"


b1 = BankAccount()
print(b1)
# 存钱
b1.savemoney(5000)
print(b1)
# 取钱
b1.withdraw(2000)
print(b1)
b1.withdraw(20000)
print(b1)
print("-------------------------------------------------------------")
'''
3.创建一个图形类体系，展示多态特性：
要求：
- 基类 `Shape`：
  - 定义方法 `area()` 和 `perimeter()`，方法体用pass表示
  - 重写__str__() 返回 面积xx,周长xx
- 派生类： 重写父类的方法
  - `Rectangle`（矩形）：属性 `width`、`height`
     重写 str 展示  宽 高 面积 周长
  - `Circle`（圆形）：属性 `radius`
  重写 str 展示 半径 面积 周长
  - `Triangle`（三角形）：属性 `a`、`b`、`c`（三边长）三边满足三角形的要求才能赋值 否则将 a b c 的值赋值为-1
     重写 str 展示 三边 面积 周长
- 创建函数 `print_shape_info(shape)`，接收任何形状对象并打印其面积和周长
- 测试创建对象 传入print_shape_info 查看结果
'''


class Shape:
    def area(self):
        pass

    def perimeter(self):
        pass

    def __str__(self):
        return f"面积:{self.area()},周长:{self.perimeter()}"


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return (self.width + self.height) * 2

    def __str__(self):
        # return f"宽:{self.width},高:{self.height},面积:{self.area()},周长:{self.perimeter()}"
        return f"矩形的宽:{self.width},高:{self.height},{super().__str__()}"


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * (self.radius ** 2)

    def perimeter(self):
        return 2*3.14*self.radius

    def __str__(self):
        return f"圆的半径是:{self.radius},{super().__str__()}"


class Triangle(Shape):
    def __init__(self, a, b, c):
        if a+b>c and a+c>b and b+c>a and a>0 and b>0 and c>0:
            self.a = a
            self.b = b
            self.c = c
        else:
            self.a = -1
            self.b = -1
            self.c = -1

    def area(self):
        p=self.perimeter()/2
        return (p*(p-self.a)*(p-self.b)*(p-self.c))**0.5

    def perimeter(self):
        return self.a+self.b+self.c

    def __str__(self):
        return f"三角形的三边是:{self.a,self.b,self.c},{super().__str__()}"


r1 = Rectangle(20, 10)

# print(r1)
# print(r1.__str__())
c1=Circle(9)

t1=Triangle(3, 4, 5)

# 创建函数 `print_shape_info(shape)`，接收任何形状对象并打印其面积和周长


def print_shape_info(s):
    # print(s)
    print(s.__str__())


print_shape_info(r1)
print_shape_info(c1)
print_shape_info(t1)