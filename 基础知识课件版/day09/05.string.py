"""
string: 有很多常用的字符串常量值
"""


import string

print(string.ascii_lowercase)
print(string.ascii_uppercase)
print(string.ascii_letters)#abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ

print(string.digits)#0123456789
print(string.octdigits)#01234567
print(string.hexdigits)#0123456789abcdefABCDEF

print(string.punctuation)#!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~

print(string.whitespace)#  ' \t\n\r\v\f'

print(string.printable)
# 首字母大写
print(string.capwords("hello world bob jim"))
