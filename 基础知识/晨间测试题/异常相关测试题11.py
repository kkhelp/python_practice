"""
@Author: 匿名用户
@Date: 2026/12/12 08:30
@Desc: 测试题11
"""
"""
1. 说出三个常见的异常 并说明在什么场景下触发
    TypeError: unsupported operand type(s) for +: 'int' and 'str'
    类型异常，不同类型进行运算且无法进行数据转换时会触发
    ZeroDivisionError: division by zero
    除数不能为0异常
    ValueError: invalid literal for int() with base 10: '3.14'
    数据异常，需要int数据却接受到str数据
    IndexError: list index out of range
    索引下标异常，访问列表元组时，list[idx] idx超出列表长度
2、简答题
    0.try except else finaly 都在什么情况下执行
        try：没发生异常时执行
        except 捕获到指定的异常时触发
        else 没有发生异常时执行
        finaly 不管有无异常都执行
    1.什么是 上下文管理器协议
        在with中使用的协议，即会自动调用的 enter() 和 exit() 方法
    2.异常的抛出方式
        raise 异常类型(异常信息)
        assert 条件: 错误信息 --> 断言，条件为假时抛出异常

三、编程题
1. 编写一段 Python 代码，尝试将字符串 "123abc" 转换为整数，
   如果转换失败，捕获 ValueError 异常，将异常信息记录到一个文本文件 error.log 中。

2. 创建一个人的类 两个实例属性 name age 对age 进行改名式封装  给年龄赋值时 进行判断
   如果年龄小于 0，抛出一个自定义异常 InvalidAgeError；
   如果年龄大于 150，抛出 UnrealisticAgeError。这两个自定义异常类都继承自Exception类
   调用该函数并传入一个不合法的年龄值，捕获并处理异常。
   输出对象
"""
# 编写一段 Python 代码，尝试将字符串 "123abc" 转换为整数，
#    如果转换失败，捕获 ValueError 异常，将异常信息记录到一个文本文件 error.log 中。
str1 = "123abc"
try:
    num = int(str1)
except ValueError as e:
    with open("error.log", "a", encoding="utf-8") as f:
        # 获取异常的完整信息
        f.write(str(e))
except Exception as e:
    print("未知异常", e)

# 创建一个人的类 两个实例属性 name age 对age 进行改名式封装  给年龄赋值时 进行判断
#    如果年龄小于 0，抛出一个自定义异常 InvalidAgeError；
#    如果年龄大于 150，抛出 UnrealisticAgeError。这两个自定义异常类都继承自Exception类
#    调用该函数并传入一个不合法的年龄值，捕获并处理异常。
#    输出对象
class InvalidAgeError(Exception):
    pass


class UnrealisticAgeError(Exception):
    pass


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    @property
    def age(self):
        return self.__age
    @age.setter
    def age(self, age):
        if age < 0:
            raise InvalidAgeError("年龄不能小于0")
        if age > 150:
            raise UnrealisticAgeError("年龄不能大于150")
        self.__age = age
    def __str__(self):
        return f"姓名：{self.name}，年龄：{self.age}"

p1 = Person("张三", 18)
# p1 = Person("张三", -20)
# p1 = Person("张三", 200)
print(p1)