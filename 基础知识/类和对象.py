"""
@Author: 匿名用户
@Date: 2026/12/4 21:03
@Desc: 类和对象
"""

"""
1.定义一个矩形类 有长宽两个实例属性
  定义方法 返回 周长
  定义方法 返回 面积
  定义方法 返回 所有信息
  矩形的长:6 宽3 面积:18 周长:18
"""
class Rectangles(object):
    # length = 0
    # witch = 0
    def __init__(self, length, witch):
        self.length = length
        self.witch = witch
    # 计算周长
    def perimeter(self):
        return (self.length + self.witch) * 2
    def area(self):
        return self.length * self.witch
    def get_all_info(self):
        return f"矩形长度：{self.length} 宽度：{self.witch}"

# rec = Rectangles(6, 3)
# print(rec.perimeter())
# print(rec.area())
# print(rec.get_all_info())

class Engine:
    def start(self):
        print("引擎启动")

class Car:
    def __init__(self):
        self.engine = Engine() # 类的组合
    def start(self):
        self.engine.start()
        print("汽车启动")

car = Car()
car.start()




