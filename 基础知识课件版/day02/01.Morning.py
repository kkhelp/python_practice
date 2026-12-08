"""
1.在安装好 Python 环境后，打开命令行窗口，输入什么命令可以查看当前安装的 Python 版本？
    cmd
    python --version
2.以下 Python 代码有什么错误？
  print('Hello World) 引号成对出现

3.编写一个 Python 程序，用变量定义自己的名字,年龄,身高 并输出

4.小整数池的作用?范围是多少
  对内存空间优化  [-5,256]
5.如何精确表示一个小数
   from decimal import Decimal
   d1=Decimal('0.1')
6.如何查看一个变量的类型,如何判断一个对象是否属于一个类型?
   type(对象)
   isinstance(对象,类型) 判断左边的对象是否属于右边的类型 既可以是当前类型也可以是当前类型的父类
7.标识符的命名规则和规范
   标识符: 在python中 所有需要自定义的名字
   规则:
       1.字母数字下划线组成
       2.不能数字开头
       3.严格区分大小写
       4.不能是python中的关键字
   规范:
       1.见名知意
       2.多个单词组成
            大驼峰  XxxYyyZzz  类名
            蛇形  xxx_yyy_zzz  变量 函数  常量
8.代表False的值有哪些?
   0 '' "" False 空容器 None 0.0
9.转义字符中 \n \t的作用是什么

"""

name="张三"
age=20
height=1.78
print(name,age,height)
print("姓名:",name,"年龄:",age,"身高:",height)

print(0.1+0.2)

from decimal import Decimal



f1=33_3.12_3
print(f1)


print(ord('C')) #-- 67
print(chr(98)) # b