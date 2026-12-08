"""
@Author:志哥
@Date:2026/12/1 15:19
@Desc:标识符

标识符: 在python中 对 变量名 常量名 函数名 类名 对象名 等 命名时 采用的字符序列
    规则:
        1.由字母(A-Za-z) 数字 下划线组成
        2.数字不能开头
        3.严格区分大小写
        4.不能是python中的关键字
    规范:约定成俗
        1.见名知意
        2.多个单词组成
            大驼峰命名  每一个单词的首字母大写  XxxYyyZzz  类名
            小驼峰      第一个单词的首字母小写从第二个单词开始首字母大写  xxxYyyZzz
            蛇形命名法   每一个单词之间使用下划线连接  xxx_yyy_zzz  函数名 变量名 对象名

关键字: 在python中有特殊含义的单词或字符串

"""

name1="张三"
max_value=100
print(name1)
print(max_value)
# 允许不建议使用
# 安琪拉="米莱迪"
# print(安琪拉)

name="王安石"
NAME="辛弃疾"
print(name,NAME)



# def=666

age=30
gender='男'

a=10
aa=20
aaaa=35
aaaaaa=99


# 从keyword模块中 导入 kwlist资源
from keyword import kwlist


# print(kwlist)

for e in kwlist:
    print(e)
