"""
宏观的封装:
        高内聚: 模块内部的问题自己独立解决
        低耦合: 模块与模块之间关联程序越低越号

微观的封装: 对属性封装
       约定式封装:  1. 属性前+ _
                  2. 提供 set_属性名(参数)  设置属性
                     提供  get_属性名()    获取属性
       改名式封装: 1.属性前 + __   _类名__属性名
                 2. 提供 set_属性名(参数)  设置属性
                     提供  get_属性名()    获取属性
       接口式封装: 1.属性前 + __   _类名__属性名
                 2.使用装饰器 @property 简化 set_属性名 和 get_属性名() 方法的声明和调用
                 3.先写get 再写 set
"""

# region 约定式封装
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self._age = age
#
#     def set_age(self, age):
#         if 0<=age<=150:
#             self._age = age
#         else:
#             print(f"您的年龄{age}有误,保持之前的年龄")
#
#     def get_age(self):
#         return self._age
#
#
# p1=Person("张三",20)
# print(p1.name,p1.get_age())
# p1.set_age(2000)
# print(p1.name,p1.get_age())
# endregion



#region  改名式封装
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.__age = age
#
#     def set_age(self, age):
#         if 0<= age <= 100:
#             self.__age = age
#         else:
#             print("您的年龄有误")
#
#     def get_age(self):
#         return self.__age
#
#
#
#
# p1=Person("张三",20)
# print(p1.name,p1.get_age())
# p1.set_age(30)
# print(p1.name,p1.get_age())
# # print(p1.__dict__)
# # p1._Person__age=2000
# # print(p1.__dict__)
#
# # print(p1.name,p1.__age)
#endregion


#接口式封装

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age # 触发set执行

    @property
    def age(self):
        print("get 执行了......")
        return self.__age

    @age.setter
    def age(self, age):
        print("set 执行了.....")
        if 0<=age<=150:
            self.__age = age
        else:
            print("您的年龄有误.....,将年龄设置为 0")
            self.__age=0

p1=Person("李四",30000)
print(p1.name,p1.age)
# p1.age=18 # 会调用 set()
# print(p1.age) # 会调用 get()

