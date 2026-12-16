"""
    0.闭包有什么作用?如何实现闭包?
     作用:延长嵌套变量的生命周期
     闭包:  1.有函数的嵌套
           2.内部使用了外部函数的变量
           3.外部函数返回内部函数的对象


    1.说出三大命名空间和四大作用域
       三大命名空间: 内建  全局  局部
       四大作用域: 局部 嵌套 全局 内建
                 l    e   g   b

       __name__ 的作用是什么?
            __name__:作为主模块执行 __main__
            __name__:作为导入模块执行 模块名



    2.创建一个简单的 Python 模块math_operations.py，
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
from collections import defaultdict

'''
    2.创建一个简单的 Python 模块math_operations.py，
    其中定义两个函数add和multiply，分别用于实现两个数的加法和乘法运算。
    在Morning.py 文件中导入该模块，并调用这两个函数计算3 + 5和3 * 5的结 果。
    分别测试导入所有资源 导入指定的资源
    
# from math_operations import *
#
#
# print("morning",add(9,5))



from math_operations import add

print(add(1, 2))
from math_operations import *

print(add(1,3))
print(_multiply(5,7))
'''

'''
 3. 键盘输入出生日期 年月日 计算一共出生了多少天
    请您输入出生日期
    2000-09-08
    从出生到现在一共过了xxxx天
      提示: 将字符串日期转为日期对象 , 用现在的时间-出生日期即可

from datetime import datetime

#1.键盘输入出生日期
bir_str=input("请您输入出生日期:")
#2.将字符串日期转为日期对象
bir_date = datetime.strptime(bir_str,"%Y-%m-%d")
#3.获取当前的时间
today=datetime.today()
#4.现在的时间-出生日期
result = today-bir_date
print(result,type(result),result.days)# timedelta
#5.输出结果
print(f"从出生到现在一共过了{result.days}天")
'''

'''
 4.words = ['apple', 'banana', 'cherry', 'date', 'apricot']
    按照名字的首字母进行分组 提示: defaultdict(list)
    # 输出: {'a': ['apple', 'apricot'], 'b': ['banana'], 'c': ['cherry'], 'd': ['date']}
'''

words = ['apple', 'banana', 'cherry', 'date', 'apricot']

d1=defaultdict(list)

print(d1)

for word in words:
    #获取每一个单词的首字母
    first_w = word[0]

    d1[first_w].append(word)




print(d1)
print(dict(d1))


