"""
1.定义一个矩形类 有长宽两个实例属性
  定义方法 返回 周长
  定义方法 返回 面积
  定义方法 返回 所有信息
      矩形的长:6 宽3 面积:18 周长:18
"""
class Rectangle:
    def __init__(self, length,width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return (self.length+self.width)*2

    def get_info(self):
        a = self.area()
        return f"矩形的长:{self.length} 宽:{self.width} 面积:{a} 周长:{self.perimeter()}"

r1=Rectangle(20,10)
info = r1.get_info()
print(info)
print("---------------------------")
'''
2.定义一个类 生日类 有三个属性 年 月 日
    定义一个方法 返回 生日是:xxxx年xx月xx日
    定义一个类员工类 有两个实例属性 name 生日  
    定义一个方法 返回信息
        张三 的 生日是:xxxx年xx月xx日 
'''

class Birthday:
    def __init__(self,year,month,day):
        self.year = year
        self.month = month
        self.day = day

    def get_bir_info(self):
        return f"生日是:{self.year}年{self.month}月{self.day}日"

class A:
    pass
class Employee:
    def __init__(self,name,birthday):
        self.name = name
        self.birthday = birthday

    def get_info(self):
        # return f"{self.name} 的 生日是:{self.birthday.year}年{self.birthday.month}月{self.birthday.day}日"
        return f"{self.name} 的 {self.birthday.get_bir_info()}"

b1=Birthday(2000,3,4)
e1=Employee("张三",b1)
info = e1.get_info()
print(info)




