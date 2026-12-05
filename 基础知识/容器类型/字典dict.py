"""
@Author: 匿名用户
@Date: 2026/12/5 16:38
@Desc: 字典dict
"""






"""
字典练习
"""
str1 = "asgsgmdogioagoeioan"
dict_str = {}
for n in str1:
    if n in dict_str:
        dict_str[n] += 1
    else:
        dict_str[n] = 1
print(dict_str, " dict_str")


