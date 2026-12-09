"""
@Author: 匿名用户
@Date: 2026/12/9 14:56
@Desc: 常用的魔术方法
所有类都隐式继承自 object，因此所有类都拥有 object 的属性和方法，
无需手动调用，满足条件时会自动调用。
可以对这些属性和方法进行重写，以实现自定义行为。
如 __str__(), __repr__(), __eq__(), __ne__(), __lt__(), __le__(), __gt__(), __ge__() 等
常用的魔术方法有：
__str__() 方法用于返回对象的字符串表示，通常用于打印对象时显示友好的信息。
__repr__() 方法用于返回对象的官方字符串表示，通常用于开发者，应该返回一个可以用于重新创建对象的字符串。
__eq__() 方法用于比较两个对象是否相等，通常用于比较对象的属性。
__ne__() 方法用于比较两个对象是否不相等，通常用于比较对象的属性。
__lt__() 方法用于比较两个对象是否小于，通常用于比较对象的属性。
__le__() 方法用于比较两个对象是否小于等于，通常用于比较对象的属性。
__gt__() 方法用于比较两个对象是否大于，通常用于比较对象的属性。
__ge__() 方法用于比较两个对象是否大于等于，通常用于比较对象的属性。
"""
class Student:
    def __init__(self, name, age, score):
        self.name = name
        self.age = age
        self.score = score
    def __str__(self):
        return f"Student(name={self.name}, age={self.age}, score={self.score})"
    def __eq__(self, other):
        return self.score == other.score
    def __ne__(self, other):
        return self.score != other.score
    def __lt__(self, other):
        return self.score < other.score
    def __le__(self, other):
        return self.score <= other.score
    def __gt__(self, other):
        return self.score > other.score
    def __ge__(self, other):
        return self.score >= other.score
