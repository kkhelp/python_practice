"""
@Author: 17932
@Date: 2026/12/2 9:52
@Desc: 字符串相关方法
"""
str1 = "下面按功能分类梳理，标注高频方法和容易踩坑的点。"
str2 = "Hello World"
str3 = "asdfgh zxcvbn"
# 查找指定字符串，返回索引。找不到返回-1
print(str1.find('功'))
# 查找指定字符串，返回索引。找不到抛出异常
print(str2.index("o"))
# 统计子串出现的次数
print(str2.count("o"))


# # 将str2全部转换成大写
# print(str2.upper())
# # 全转小写
# print(str2.lower())
# # print(str1.upper())
# # 只首字符（第一个字符）大写
# print(str3.capitalize())
# # 每个单词首字符大写
# print(str3.title())
# # 大小写互换
# print(str2.swapcase())
# # 更彻底的小写化
# print(str2.casefold())