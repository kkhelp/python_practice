"""
1. 说出三个常见的异常 并说明在什么场景下触发

2、简答题
    0.try except else finaly 都在什么情况下执行
    1.什么是 上下文管理器协议
    2.异常的抛出方式

三、编程题
1. 编写一段 Python 代码，尝试将字符串 "123abc" 转换为整数，
   如果转换失败，捕获 ValueError 异常，将异常信息记录到一个文本文件 error.log 中。

2. 创建一个人的类 两个实例属性 name age 对age 进行改名式封装  给年龄赋值时 进行判断
   如果年龄小于 0，抛出一个自定义异常 InvalidAgeError；
   如果年龄大于 150，抛出 UnrealisticAgeError。这两个自定义异常类都继承自Exception类
   调用该函数并传入一个不合法的年龄值，捕获并处理异常。
   输出对象
"""

'''
1. 说出三个常见的异常 并说明在什么场景下触发
    TypeError: unsupported operand type(s) for +: 'int' and 'str'
    ValueError: invalid literal for int() with base 10: '3.14'
    ZeroDivisionError: division by zero
    IndexError: list index out of range
    RecursionError: maximum recursion depth exceeded
'''

# print(3+"3")

# int("3.14")

# n=10/0

# l1=[1,2,3,4]
# print(l1[20])

# def a():
#     a()
#
# a()

'''
2、简答题
    0.try except else finaly 都在什么情况下执行 放什么内容
    try: 
       可能发生异常的代码
    except 一个异常类型:
    except 一个异常类型 as e:
    except (异常类型1,异常类型2,...) as e:
    except:
         兜底操作
    else:
        没有发生异常会执行的代码     
    finally:
        无论如何都会执行的代码    
    
    1.什么是 上下文管理器协议
       
       with 表达式 as 变量名:
            __enter__:进入
                变量名的值: 是__enter__方法的返回值
            __exit__:退出
    2.异常的抛出方式
        自动:
            一旦发生异常后 就会产生一个异常对象 如果没有处理 则沿着调用关系逐级向上抛出 直到抛给python解释器
            1.打印异常的详细信息
                       1.1异常的抛出轨迹
                       1.2异常的类型
                       1.3异常的原因
            2.终止程序
        手动:
            raise 一个异常对象
            assert 表达式 False

'''
'''
1. 编写一段 Python 代码，尝试将字符串 "123abc" 转换为整数，
   如果转换失败，捕获 ValueError 异常，将异常信息记录到一个文本文件 error.log 中。
   try:
    result = int("123abc")
    print(result)
except ValueError as e:
    f = open("error.log","w",encoding="utf-8")
    f.write(str(e))
    f.close()
    
------    
try:
    result = int("123abc")
    print(result)
except ValueError as e:
   with open("error.log","a",encoding="utf-8") as f:
       f.write(str(e)+"\n")
print("GameOver")
'''
'''
2. 创建一个人的类 两个实例属性 name age 对age 进行改名式封装  给年龄赋值时 进行判断
   如果年龄小于 0，抛出一个自定义异常 InvalidAgeError；
   如果年龄大于 150，抛出 UnrealisticAgeError。这两个自定义异常类都继承自Exception类
   调用该函数并传入一个不合法的年龄值，捕获并处理异常。
   输出对象
'''


class InvalidAgeError(Exception):
    pass


class UnrealisticAgeError(Exception):
    pass


class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, age):
        if age < 0:
            raise InvalidAgeError("年龄不能是负数")
        if age > 150:
            raise UnrealisticAgeError("建国后禁止成精")

        self.__age = age

    def __str__(self):
        return f"姓名:{self.name},年龄:{self.__age}"


try:
    p1 = Person("张三", 20)
    print(p1)
    p1.age = 300
    print(p1)
# except    InvalidAgeError as e:
#     print(e)
# except    UnrealisticAgeError as e:
#     print(e)

# except (InvalidAgeError, UnrealisticAgeError) as e:
#     print(e)

#except:

except Exception as e:
    print(e)


print("GameOver")
