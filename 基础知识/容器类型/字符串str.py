"""
@Author: 匿名用户
@Date: 2026/12/5 14:02
@Desc: 字符串str
创建字符串：
"""
# str1 = "12"
# print(bool(''))

# str1 = "Hello_Python"

# （1）容器通用操作
# - 检查元素x是否为容器中的成员：x in container
# print('p' in str1) # False
# print('H' in str1) # True
# print(chr(122))
# - 获取容器的长度：len(container)
# print(len(str1))
# - 遍历容器：for x in container:
# for n in str1:
#     print(n, end=",")
# print()
# - 容器：找最大值max(container)、最小值min(container)
# print(max(str1), " max")
# print(min(str1), " min")
# - 容器元素求累加和：sum(container) 要求元素是数值类型
# print(sum(str1), " sum") # 非数值类型抛异常 TypeError

# （2）序列通用操作
#
# - 访问序列的元素
#
#   - 根据索引方式访问序列的元素：例如sequence[0]
#   - 通过切片方式访问序列的元素：例如sequence[1:3]
# - 获取元素x的索引：sequence.index(x)
# - 序列拼接相加：sequence1 + sequence2
# - 序列乘法：sequence1 * n
# - 元素x数量统计：sequence.count(x)
# - 遍历列表元素：x代表元素，i代表元素索引，sequence代表序列
#   - for x in sequence
#   - for i in range(len(sequence))
#   - for i,x in enumerate(sequence)
# for idx, val in enumerate(str1):
#     print(idx, val)

"""
字符串常用函数
"""
# str_num = "54684615"
# str2 = "abcsdfabcfgh"
# | str.replace(old,new[,max])      | 把将字符串中的old替换成new,如果指定max，则替换不超过max次    |
# print(str2.replace("a", "0"))
# print(str2.replace("a", "0", 1))
# | ----------------------------------- | ------------------------------------------------------------ |
# | str.split([x][,n])              | 按x分隔字符串，默认按任何空白字符串分隔并在结果中丢弃空字符串。可指定最大分隔次数 |
# str1 = "abcdefghijklmnopqrstuvwxyz"
# print(str1.split('b'))
# | str.rsplit([x][,n])             | 与split()类似，从右边开始分隔                                |
# | x.join(seq)                     | 以x作为分隔符，将序列中所有的字符串合并为一个新的字符串      |
# | str.strip([x])                  | 截掉字符串两边的空格或指定字符                               |
# | str.lstrip([x])                 | 截掉字符串左边的空格或指定字符                               |
# | str.rstrip([x])                 | 截掉字符串右边的空格或指定字符                               |
# | str.removeprefix()              | 截掉字符串指定前缀                                           |
# | str.removesuffix()              | 截掉字符串指定后缀                                           |
# | str.upper()                     | 将所有字符转为大写                                           |
# | str.lower()                     | 将所有字符转为小写                                           |
# | str.swapcase()                  | 反转字符串中字母大小写                                       |
# | str.capitalize()                | 将字符串第一个字母变为大写，其他字母变为小写                 |
# | str.title()                     | 将字符串每个单词首字母大写                                   |
# | len(str)                        | 返回字符串长度                                               |
# | max(str)                        | 返回字符串中最大值                                           |
# | min(str)                        | 返回字符串中最小值                                           |
# | str.find(x[,start][,end])       | 返回字符串中第一个x的索引值，不存在则`返回-1`，可指定字符串开始结束范围 |
# | str.rfind(x[,start][,end])      | 与find()类似，从右边开始查找                                 |
# | str.index(x[,start][,end])      | 返回字符串中第一个x的索引值，不存在则`报错`，可指定字符串开始结束范围 |
# | str.rindex(x[,start][,end])     | 与index()类似，从右边开始查找                                |
# | str.count(x[,start][,end])      | 返回字符串中x的个数，可指定字符串开始结束范围                |
# | str.startswith(x[,start][,end]) | 检查字符串是否以x开头，可指定字符串开始结束范围              |
# | str.endswith(x[,start][,end])   | 检查字符串是否以x结尾，可指定字符串开始结束范围              |
# | str.isspace()                   | 检查字符串是否非空且只包含空白                               |

# str2 = "{a}bcdefghijklmnopqrstuvw{xyz}"
# new_str2 = str2.format_map({"a": '97', "xyz": "99"})
# # print(new_str2[0])
# print(new_str2)

# text = "hello-world-python"
# partition_result = text.partition('-')
# print(f"'{text}' 以 '-' 分割 = {partition_result}")

# str1 = "abc"
# str.center()
# new_str1 = str1.center(10, "=")
# 字符串居中对齐，其余位置填充指定符号
# print(new_str1, "|str.center ") # ===abc====


"""
字符串练习
"""
# from collections import Counter
# 找到一个字符串中出现字数最多的字符
# l_str = "I have a dream that my four little children will one day live in a nation where they will not be judged by the color of their skin but by the content of their character."
# new_str = l_str.replace(" ", "").lower()
# print(new_str)
# 只能找到第一个匹配项
# print(max(new_str, key=new_str.count), new_str.count('e'))

# 使用现成的方法，获取每个字符出现的次数，然后 most_common 获取出现最多次数的字符列表
# print(Counter(new_str).most_common(1))

# max_str_list = []
# max_num = 0
# for n in range(97, 123):
#     ch = chr(n)
#     ct = new_str.count(ch)
#     if max_num < ct:
#         max_str_list.clear()
#         max_num = ct
#         max_str_list.append(ch)
#     elif max_num == ct:
#         max_str_list.append(ch)
# print(max_str_list, max_num)

# z_num = []
# max_num = 0
# max_str = new_str[0]
# for n in new_str:
#     a = new_str.count(n)
#     if n not in z_num:
#         z_num.append(n)
#         if max_num < a:
#             max_num = a
#             max_str = n
#     else:
#         continue
# print(z_num,max_str , max_num)

# dict1 = {}
# for (idx, val) in enumerate(new_str):
#     num = new_str.count(val)
#     if val not in dict1.keys():
#         dict1[val] = num
#     else:
#         continue
# print(dict1)

