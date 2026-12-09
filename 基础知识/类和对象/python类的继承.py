"""
@Author: 匿名用户
@Date: 2026/12/9 14:04
@Desc: python继承
继承：
    父类和子类
    子类继承父类的属性和方法
    子类可以重写父类的方法
    子类可以添加新的属性和方法
    子类可以调用父类的方法
        super().方法名 调用父类的方法
    子类可以调用父类的属性
        super().属性名

继承的语法：（显示继承关系）
    class 子类名(父类名):
        pass
object 是所有类的父类，即所有类都隐式继承自 object，因此所有类都拥有 object 的属性和方法，
如 __str__(), __repr__(), __eq__(), __ne__(), __lt__(), __le__(), __gt__(), __ge__() 等

继承的优缺点：
    优点：
        代码复用
        提高代码的可维护性
    缺点：
        子类依赖于父类，如果父类方法修改，子类方法可能需要修改
        子类和父类耦合度高，不利于代码的扩展和维护

实例方法重写：子类定义与父类相同名称的方法，从而实现重写父类方法
方法重写快捷键：
    Ctrl + O

类方法重写：子类定义与父类相同名称的方法，从而实现重写父类方法
    子类:
        @classmethod
        def 方法名(cls):
            super().方法名() # 调用父类方法时，父类方法中的cls接收的是子类实例
            父类名.方法名() # 此时调用父类方法与子类无关，父类方法中的cls接收的是父类实例

静态方法重写：子类定义与父类相同名称的方法，从而实现重写父类方法
    子类:
        @staticmethod
        def 方法名():
            super().方法名() # 抛出错误，无法调用父类方法
            父类名.方法名()
"""
"""class Parent:
    def __init__(self, name):
        self.name = name
    def print_info(self):
        print(f"{self.name} hello!")
    @classmethod
    def print_cla_name(cls):
        print(f"{cls.__name__} hello! 类方法")
    @staticmethod
    def print_static_name():
        print(f"{__class__.__name__} hello! 静态方法")

class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name) # 实例化父类，执行父类初始化逻辑
        self.age = age
    # 重写父类的实例方法
    def print_info(self):
        print(f"{self.name} is {self.age} years old. hello!")
    # 重写父类的类方法
    @classmethod
    def print_cla_name(cls):
        super().print_cla_name() # Child hello!
        Parent.print_cla_name() # Parent hello!
        print(f"{cls.__name__} hello! 类方法") # Child hello!
    @staticmethod
    def print_static_name():
        # super().print_static_name() # 不能通过super()调用父类方法
        Parent.print_static_name() # Parent hello! 静态方法
        print(f"{__class__.__name__} hello! 静态方法") # Child hello! 静态方法

c1 = Child("Tom", 10)
c1.print_info()
c1.print_cla_name()
c1.print_static_name()"""

"""
多继承：一个类继承多个父类
依据MRO（Method Resolution Order）方法解析顺序来确定方法的调用顺序.
多继承下，super()不是指向父类，可以理解成MRO链条的下一个
MRO的解析顺序可以通过__mro__属性查看
解析规则：先找自身，在从左到右找父类
"""

