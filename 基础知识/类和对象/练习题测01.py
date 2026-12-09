"""
@Author: 匿名用户
@Date: 2026/12/9 20:52
@Desc: 练习题测01
"""
""". 矩形类
定义 Rectangle，用 __init__ 接收宽和高；提供 area()、perimeter()、is_square()；实现 __str__ 输出 Rectangle(3x4)。
验收：宽高为负数时抛 ValueError。
知识点：__init__、实例方法、__str__、参数校验。
"""
class Rectangle:
    def __init__(self, height: int|float, width: int|float):
        self.height = height
        self.width = width

    # 通过 @property + setter 来实现数据校验
    """@property
    def height(self):
        return self.__height
    @height.setter
    def height(self, val):
        if val < 0:
            raise ValueError("height must be positive numbers.")
        self.__height = val
    @property
    def width(self):
        return self.__width
    @width.setter
    def width(self, val):
        if val < 0:
            raise ValueError("width must be positive numbers.")
        self.__width = val"""

    # 通过 __setattr__ 拦截所有属性赋值 来实现数据校验
    def __setattr__(self, key, value):
        if key in ('height', 'width') and value < 0:
            raise ValueError("Width and height must be positive numbers.")
        super().__setattr__(key, value)

    def area(self):
        return self.height * self.width
    def perimeter(self):
        return 2 * (self.height + self.width)
    def is_square(self):
        return self.height == self.width
    def __str__(self):
        return f"Rectangle({self.width}x{self.height})"
# rec = Rectangle(10, 4)
# print(rec.area())
# print(rec.perimeter())
# print(rec.is_square())
# print(rec)

"""
题干：定义一个 User 类，每创建一个实例，类属性 count 加 1。提供一个类方法 get_count() 返回当前实例总数。
再提供一个类方法 reset_count() 把计数归零。
要求：创建 3 个 User，调用 User.get_count()，再 reset_count() 后检查。
考察点：类属性 vs 实例属性、@classmethod、cls 参数。
提示：在 __init__ 里用 type(self).count += 1 或 User.count += 1，思考两者区别。
"""
class User:
    count = 0
    def __init__(self):
        pass
        # User.count += 1
        # type(self) 表示当前类
        # type(self).count += 1

    @classmethod
    def get_count(cls):
        return cls.count
    @classmethod
    def reset_count(cls):
        cls.count = 0
class Childuser(User):
    pass

# u1 = User()
# u2 = User()
# u3 = User()
# u1 = Childuser()
# u2 = Childuser()
# u3 = Childuser()
# print(User.get_count())
# User.reset_count()
# print(User.get_count())

"""
题干：定义 BankAccount 类，构造时接收 owner 和初始 balance（默认 0）。要求：balance 对外只读；
deposit(amount) 和 withdraw(amount) 都校验金额为正；取款超过余额抛自定义异常 InsufficientFunds。
要求：演示正常存取、取款超额、存入负数三种情况。
考察点：@property、私有属性约定、自定义异常、方法内校验。
提示：用 _balance 存真实余额，balance 只提供 getter。
"""
class BankAccount:
    def __init__(self, owner, balance = 0):
        self.owner = owner
        self._balance = balance





