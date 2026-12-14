"""
@Author: 匿名用户
@Date: 2026/12/9 20:52
@Desc: 练习题测01
"""
from select import select

""". 矩形类
定义 Rectangle，用 __init__ 接收宽和高；提供 area()、perimeter()、is_square()；实现 __str__ 输出 Rectangle(3x4)。
验收：宽高为负数时抛 ValueError。
知识点：__init__、实例方法、__str__、参数校验。

class Rectangle:
    def __init__(self, height: int|float, width: int|float):
        self.height = height
        self.width = width

    # 通过 @property + setter 来实现数据校验
    # @property
    # def height(self):
    #     return self.__height
    # @height.setter
    # def height(self, val):
    #     if val < 0:
    #         raise ValueError("height must be positive numbers.")
    #     self.__height = val
    # @property
    # def width(self):
    #     return self.__width
    # @width.setter
    # def width(self, val):
    #     if val < 0:
    #         raise ValueError("width must be positive numbers.")
    #     self.__width = val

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
"""
题干：定义一个 User 类，每创建一个实例，类属性 count 加 1。提供一个类方法 get_count() 返回当前实例总数。
再提供一个类方法 reset_count() 把计数归零。
要求：创建 3 个 User，调用 User.get_count()，再 reset_count() 后检查。
考察点：类属性 vs 实例属性、@classmethod、cls 参数。
提示：在 __init__ 里用 type(self).count += 1 或 User.count += 1，思考两者区别。

class User:
    count = 0
    def __init__(self):
        User.count += 1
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
"""
题干：定义 BankAccount 类，构造时接收 owner 和初始 balance（默认 0）。要求：balance 对外只读；
deposit(amount) 和 withdraw(amount) 都校验金额为正；取款超过余额抛自定义异常 InsufficientFunds。
要求：演示正常存取、取款超额、存入负数三种情况。
考察点：@property、私有属性约定、自定义异常、方法内校验。
提示：用 _balance 存真实余额，balance 只提供 getter。

class InsufficientFunds(Exception):
    
    def __init__(self, msg = "余额异常..."):
        self.message = msg
    def __str__(self):
        return self.message

class BankAccount:
    def __init__(self, owner, balance = 0):
        self.owner = owner # 拥有者
        self._balance = balance

    def get_balance(self):
        return self._balance

    def set_balance(self, val):
        if val < 0:
            raise InsufficientFunds("余额不能小于零")
        self._balance = val

    def deposit(self, amount): # 存款
        if amount < 0:
            raise InsufficientFunds("存款金额不能为负数")
        # self._balance += amount
        self.set_balance(self._balance + amount)

    def withdraw(self, amount): # 取款
        if amount < 0:
            raise InsufficientFunds("取款金额不能为负数")
        self.set_balance(self._balance - amount)

# ba = BankAccount("张三", 1000)
# ba.deposit(100)
# print(ba.get_balance())
# ba.withdraw(20000)
# print(ba.get_balance())
"""
"""
题干：定义 MathUtils 类，包含：@staticmethod add(a, b) 返回两数之和；
@classmethod from_string(cls, s) 接收 "3,4" 形式的字符串，返回 cls(3, 4)。
再定义 __init__(self, a, b) 保存两个数，__str__ 输出 (a, b)。
要求：分别用 MathUtils.add(1, 2) 和 MathUtils.from_string("3,4") 调用。
考察点：@staticmethod 与 @classmethod 的区别、类方法作为替代构造器。
提示：静态方法不接收 self/cls；类方法第一个参数是 cls。

class MathUtils:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def __str__(self):
        return f"({self.a}, {self.b})"

    @classmethod
    def from_string(cls, s):
        l = s.split(",")
        return f"cls({'，'.join(l)})"

    @staticmethod
    def add(a, b):
        return a + b

# print(MathUtils.add(1, 2))
# print(MathUtils.from_string("3,4"))
"""
"""
题干：定义 Point 类，接收 x, y。要求 __repr__ 返回 Point(1, 2) 形式，__str__ 返回 (1, 2) 形式。
要求：分别用 print(p)、print(repr(p))、在列表中 print([p]) 观察输出。
考察点：__str__ 面向用户、__repr__ 面向开发者；容器打印时用 repr。
提示：只定义 __repr__ 时，print 也会回退到它。

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __str__(self):
        return f"({self.x}, {self.y})"
    def __repr__(self):
        return f"Ponit({self.x}, {self.y})"
# print(Point(1,2)) # (1, 2)
# p = Point(5,6)
# print([p]) # [Ponit(5, 6)]
"""

"""
题干：定义 Dog 类，类属性 species = "Canis lupus"。
创建 d1 = Dog() 和 d2 = Dog()。执行 d1.species = "狼"，
然后打印 d1.species、d2.species、Dog.species。
要求：解释三个输出为什么不同；再改为 Dog.species = "狼" 重新观察。
考察点：实例属性赋值会“遮蔽”类属性，而不是修改类属性。
提示：用 d1.__dict__ 和 Dog.__dict__ 查看属性到底存在哪。

class Dog:
    species = "Canis lupus"
    def __init__(self):
        pass

# d1 = Dog()
# d2 = Dog()
# d1.species = "狼"
# print(d1.species, d2.species)
# print(Dog.species, "Dog.species")
# print(d1.__dict__, "d2.__dict__")
# print(Dog.__dict__, "\nDog.__dict__")
"""
"""
题干：定义 Vector 类，接收 x, y。实现：__add__（向量相加）、__sub__（相减）、__mul__（乘以标量）、
__eq__（比较坐标）、__abs__（返回模长）、__str__。
要求：演示 v1 + v2、v1 - v2、v1 * 3、v1 == v2、abs(v1)绝对值。
考察点：运算符重载、返回新对象而非修改自身。
提示：__mul__ 要处理 3 * v 的情况，需实现 __rmul__。

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __add__(self, other):
        return self.x + other.x, self.y + other.y
"""
"""
题干：定义 Playlist 类，内部用列表保存歌曲名。实现 add(song)、__len__、
__getitem__（支持索引和切片）、__iter__、__contains__。
要求：演示 len(pl)、pl[0]、for s in pl、"歌名" in pl。
考察点：让自定义对象像内置容器一样工作。
提示：实现了 __getitem__ 后，for 循环也能工作，但显式实现 __iter__ 更清晰。


class Playlist(object):
    def __init__(self, ls = None):
        self.songs = list(ls) if ls else []
    def __len__(self): # 返回对象的长度
        return len(self.songs)
    # 触发时机
    # 让对象支持 obj[key] 这种下标访问
    def __getitem__(self, item):
        # print(f"__getitem__ 触发了, {item=}")
        # l = len(self.songs)
        if isinstance(item, slice):
            return Playlist(self.songs[item])
        # if isinstance(item, str): # 测试将数值字符串转成int
        #     return self.songs[int(item)]
        # if item >= self.__len__(): raise IndexError("Playlist index out of range")
        return self.songs[item]
    # 作用：让对象支持迭代
    def __iter__(self):
        # 使用 list 自身的迭代器 最方便 不易出错
        return iter(self.songs) # 返回一个迭代器
    # 作用：让对象支持 in 关键字
    def __contains__(self, item):
        return item in self.songs
    def __eq__(self, other):
        return self.songs == other.songs

    def __str__(self):
        return f"{self.songs}"
# pl = Playlist(["song1", "song2", "song3"])
# p2 = Playlist(["song2"])
# p3 = Playlist(["song2"])
# 可以实现索引和切片访问
# print(pl[0])
# print(pl[0:2])
# print(len(pl))
# for n in pl:
#     print(n)
# print("song2" in pl)
# print(p2 == p3)
"""
"""
题干：定义不可变的 Point 类，x, y 在 __init__ 后不应被修改。实现 __eq__ 和 __hash__，
使两个坐标相同的点相等且哈希值相同。
要求：把多个 Point 放进 set，验证重复坐标只保留一个；用字典以 Point 为键。
考察点：__eq__ 与 __hash__ 的配套关系、不可变对象设计。
提示：定义 __eq__ 后 __hash__ 会变为 None，必须显式实现；哈希基于 (x, y) 元组。

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __eq__(self, other):
        if not isinstance(other, Point):
            raise TypeError("Point can't compare with other object")
        return self.x == other.x and self.y == other.y
    def __hash__(self):
        return hash((self.x, self.y))
    def __str__(self):
        return f"({self.x}, {self.y})"
    def __repr__(self):
        return f"Point({self.x}, {self.y})"
    @property
    def x(self):
        return self.__x
    @x.setter
    def x(self, v):
        self.__x = v
    @property
    def y(self):
        return self.__y
    @y.setter
    def y(self, v):
        self.__y = v

p1 = Point(1, 2)
p2 = Point(1, 2)
p3 = Point(15, 12)
print(p1 == p2)
s1 = set()
print(set({ p1, p2, p3 }))
"""

# lt = ["Lily", "Lucy", "Lucas", "Leo", "Lilei"]
# # print(type(lt[0:2]))
# # print(type(lt[0]))
# lt[0:2] = ["张三", "李四"]
# print(lt)

# dt = {"name": "张三", "age": 18}
# name, age = dt
# print(name, age)
# dt.pop("name")
# 说明：setdefault(key, default) 如果 key 存在则返回 value，否则返回 default 并设置 key:default
# temp= dt.setdefault("t", "aaaa")
# print(dt, temp)
# print(dt.get("a"))
# del dt["a"]
# print(True ^ False)
# print('b' if 1 ^ 1 else 'a')

# def callback(suss, fuil):
#     if True:
#         suss(1)
#     else:
#         fuil()
#
# callback(lambda x : print("成功", x), lambda : print("失败"))

# # print(" aa fada  ".strip())
# ll = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# print("\n".join(map(lambda x: str(x), ll)))

class Book:
    def __init__(self, book_id, book_name, book_author, book_price):
        self.book_id = book_id
        self.book_name = book_name
        self.book_author = book_author
        self.book_price = book_price
    def __str__(self):
        return f"编号:{self.book_id} 书名:{self.book_name} 作者:{self.book_author} 价格:{self.book_price}"

class BookManager(list):
    __slots__ = ()
    def __init__(self, books_list = None):
        # self.books_list = list(books_list) if books_list else []
        super().__init__(books_list if books_list else [])
        # super().__init__(books_list)

    # def __len__(self):
    #     return len(self.books_list)
    # def __getitem__(self, item):
    #     if isinstance(item, slice):
    #         return BookManager(self.books_list[item])
    #     return self.books_list[item]
    # def __iter__(self):
    #     return iter(self.books_list)
    # def __contains__(self, item):
    #     return item in self.books_list
    # def exist(self, key = "book_id", value = None):
    #     """
    #     根据属性名和属性值判断元素是否存在列表中
    #     :param value: 属性值
    #     :param key: 属性名
    #     :return:  bool
    #     """
    #     return value in { getattr(x, key) for x in self.books_list }
lt1 = [
    Book(1, "Python", "张三", 88),
    Book(2, "Java", "李四", 99),
    Book(3, "C++", "王五", 77),
    Book(4, "C", "赵六", 66),
    Book(5, "C#", "孙七", 55),
]
# bm = BookManager(lt1)
bm = BookManager()
bm[0].book_name = "C"
print(len(bm), bm[0])
# bm.append(Book(6, "C", "张三", 88))
lt1.append(Book(6, "C", "张三", 88))
for x in bm:
    print(x)
print("===================")
for x in lt1:
    print(x)
# print(bm.exist(value=8))

