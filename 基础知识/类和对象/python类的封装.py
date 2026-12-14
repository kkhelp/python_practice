"""
@Author: 匿名用户
@Date: 2026/12/9 10:38
@Desc: 封装继承和多态
封装：
    为了实现 高内聚，低耦合

    约定式封装：_属性名
        约定不能在类外部修改此属性
        在类内部定义相应的 set get 方法对该属性进行修改和读取****************

    改名式封装：__属性名
        会进行名称改写，不能在类外部修改此属性
        类内部会改写成 __属性名 -> _类名__属性名（不绝对不同版本改名前缀可能不同）
        在类外部无法直接访问 __属性名

    接口式封装：使用装饰器 @property 简化属性的set、get操作
        @property
        def 属性名(self):
            return self.__属性名
        @属性名.setter
        def 属性名(self, value):
            # 可以进行数据验证
            self.__属性名 = value
"""
"""class Person:
    def __init__(self, name, age):
        self.name = name
        self._age = age
    def get_age(self):
        return self._age
    def set_age(self, age):
        if age < 0:
            raise ValueError("年龄不能为负数")
        else:
            self._age = age
p1 = Person("张三", 20)
print(p1.get_age())
p1.set_age(-10)  # 这行代码会引发 ValueError
print(p1.get_age())"""

"""class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age
    def get_age(self):
        return self.__age
    def set_age(self, age):
        if age < 0:
            raise ValueError("年龄不能为负数")
        else:
            self.__age = age
p2 = Person("张三", 20)
print(p2.__dir__(), "p2.__dict__")  # 打印对象的属性
# __age -> _Person__age
# print(p2.__age, "p2.__age") # 会引发 AttributeError
print(p2._Person__age, "p2._Person__age")
print(p2.get_age(), "p2.get_age()")"""

"""class Person:
    def __init__(self, name, age):
        self.name = name
        # self.__age = age
        self.age = age
    @property
    def age(self):
        return self.__age
    @age.setter
    def age(self, age):
        if age < 0:
            raise ValueError("年龄不能为负数")
        else:
            self.__age = age
p3 = Person("张三", 20)
print(p3.age, "p3.age")
p3.age = 25
print(p3.age, "p3.age")"""

# class Person:
#     def __init__(self, name = None, age =  None):
#         self.name = name
#         self.age = age
#
#     @property
#     def name(self):
#         return self.__name
#     @name.setter
#     def name(self, name):
#         if name is None:
#             raise ValueError("姓名不能为空")
#         self.__name = name
#
#     @property
#     def age(self):
#         return self.__age
#
#     @age.setter
#     def age(self, age):
#         if not isinstance(age, int):
#             raise ValueError("年龄只能为整数")
#         if age < 0:
#             raise ValueError("年龄不能为负数")
#         self.__age = age
#
# p = Person("张三", 18)
# print(p.__dir__())



