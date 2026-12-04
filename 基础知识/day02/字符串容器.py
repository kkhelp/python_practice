"""
@Author: 匿名用户
@Date: 2026/12/3 10:11
@Desc: 字符串操作示例
"""
str_name = "AliceCharlieEmma"
str_name2 = "str_name2"
# str.replace(old,new[,max]) 返回新字符串
# old: 被替换的子字符串
# new: 替换后的子字符串
# max: 可选参数，指定替换的最大次数，默认替换所有匹配的子字符串
# 替换区分大小写
# str_name = str_name.replace("i", "三", 1)
# print(str_name) # Al三ceCharlieEmma

# # str.split([x][,n]) 分隔字符串
# # x: 可选参数，指定分隔符，默认为空格
# # n: 可选参数，指定分割次数，默认为-1，表示分割所有匹配的子字符串
# print(str_name.split()) # ['AliceCharlieEmma']
# print(str_name.split("i")) # ['Al', 'ceCharl', 'Emma']
# print(str_name.split("i", 1)) # ['Al', 'ceCharlieEmma']

# str.join(iterable) 将可迭代对象中的元素连接成一个字符串
# iterable: 可迭代对象，如列表、元组、字符串等
# print(' '.join(str_name))

# str.strip([chars]) 返回新字符串，去掉字符串两端的指定字符
# str1 = "AliceCharlieEmma  "
# print(str1.strip()) # AliceCharlieEmma
# print(str1.strip("A")) # liceCharlieEmma

# str.removeprefix(prefix) 返回新字符串，去掉字符串开头的指定前缀
# str.removesuffix(suffix) 返回新字符串，去掉字符串结尾的指定后缀
# str2 = "AliceCharlieEmma.zip"
# print(str2.removeprefix("Alice")) # CharlieEmma.zip
# print(str2.removesuffix(".zip")) # AliceCharlieEmma

# str.upper() 返回新字符串，将字符串中的所有小写字母转换为大写字母
# str.lower() 返回新字符串，将字符串中的所有大写字母转换为小写字母
# str3 = "AliceCharlieEmma"
# print(str3.upper()) # ALICECHARLIEEMMA
# print(str3.lower()) # alicecharlieemma

# # 判断指定字符是否在字符串中
# print('C' in str_name)
# # 获取容器的长度
# print(len(str_name))
# # 遍历字符串中的字符
# for s in str_name:
#     print(s, end=",")
# print()
# # 计算字符串中所有字符的ASCII码之和
# print(sum(ord(s) for s in str_name))
# # 通过索引访问字符串中的字符
# print(str_name[1])
# # 获取字符串中最大字符
# print(max(str_name))
# # 获取字符串中最小字符
# print(min(str_name))
