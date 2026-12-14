"""
@Author: 匿名用户
@Date: 2026/12/14 08:33
@Desc: 测试001
"""
from collections import defaultdict

"""
    0.闭包有什么作用?如何实现闭包?
        延长变量的生命周期
        实现：在函数里嵌套函数，嵌套函数中使用函数的变量，函数返回嵌套函数
    1.说出三大命名空间和四大作用域
        内置命名空间：解释器全局唯一
        全局命名空间：模块全局变量或函数
        局部命名空间：函数内部定义的变量和函数
        四大作用域：
            全局作用域：
            局部作用域：
            嵌套作用域
            内置作用域
       __name__ 的作用是什么
            判断当前模块是否作为主模块运行
            __name__ == "__main__" True 表示为主模块运行
            等于 模块名 表示作为导入的模块运行

    2.创建一个简单的 Python math_operations.py，
    其中定义两个函数add和multiply，分别用于实现两个数的加法和乘法运算。
    在Morning.py 文件中导入该模块，并调用这两个函数计算3 + 5和3 * 5的结 果。
    分别测试导入所有资源 导入指定的资源

    3.键盘输入出生日期 年月日 计算一共出生了多少天   
    请您输入出生日期
    2000-09-08
    从出生到现在一共过了xxxx天
      提示: 将字符串日期转为日期对象 , 用现在的时间-出生日期即可

    4.words = ['apple', 'banana', 'cherry', 'date', 'apricot']
    按照名字的首字母进行分组 提示: defaultdict(list)
    # 输出: {'a': ['apple', 'apricot'], 'b': ['banana'], 'c': ['cherry'], 'd': ['date']}

"""
# import math_operations
# from math_operations import add, multiply
# print(math_operations.add(3, 5))
# print(math_operations.multiply(3, 5))
from datetime import datetime
def get_brithday_day():
     # brithday = input("请您输入出生日期:")
     brithday = "2000-09-08"
     now_time = datetime.now()
     # 日期字符串转成日期对象
     d = datetime.strptime(brithday, "%Y-%m-%d")
     print(d, now_time)
     print((now_time - d).days)

get_brithday_day()

words = ['apple', 'banana', 'cherry', 'date', 'apricot']
lst1 = defaultdict(list)
for n in words:
    f = n[0]
    lst1[f].append(n)
print(lst1)
