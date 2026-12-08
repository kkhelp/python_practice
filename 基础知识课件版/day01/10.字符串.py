"""
@Author:志哥
@Date:2026/12/1 16:37
@Desc:字符串 str
   1.创建字符串: 使用单引号,双引号包裹,三个成对的单引号 双引号包裹
   2.字符串的驻留机制:
      没有特殊字符的字符串默认开启驻留机制, 相同内容在内存中只开辟一块空间
   3.常量折叠(交互环境无效) 如果字符串中有特殊字符  相同的字符串也只会开辟一块空间

"""

str1="李白"
str2='杜甫'
print(str2,type(str2))
str3='''
春眠不觉晓
处处闻啼鸟
'''

str4="""
夜来风雨声
花落知多少
"""


print(str4,type(str4))

print("-----------驻留机制---------")

str1="Hello"
str2="Hello"

print(str1,id(str1))
print(str2,id(str2))

print("-----")
str3="Hello World"
str4="Hello World"

print(str3,id(str3))
print(str4,id(str4))


