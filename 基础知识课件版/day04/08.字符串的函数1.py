
# str.replace(old,new[,max])     | 把将字符串中的old替换成new,如果指定max，则替换不超过max次    |
s1 = "HelloWorld"
# result = s1.replace("l","安琪拉")
# print("s1",s1)
# result = s1.replace("l","安琪拉",2)
# print(result)
# | ----------------------------------- | ------------------------------------------------------------ |
# str.split([x][,n])             | 按x分隔字符串，默认按任何空白字符串分隔并在结果中丢弃空字符串。可指定最大分隔次数 |

# r  ="A1B1C1D".split("1")
r  ="A1B1C1D".split("1",2)
# print(r)

# str.rsplit([x][,n])            | 与split()类似，从右边开始分隔                                |
print("A1B1C1D".rsplit('1',2))

# x.join(seq)                    | 以x作为分隔符，将序列中所有的字符串合并为一个新的字符串      |
print('-'.join(['安琪拉', '米莱迪', '妲己']))
# str.strip([x])                 | 截掉字符串两边的空格或指定字符                               |

print("--->"+" A  B  C  "+"<-----")
print("--->"+"  A  B  C  ".strip()+"<-----")
print("--->"+"%%%A%%%B%%%C%%%".strip('%')+"<-----")
# str.lstrip([x])                | 截掉字符串左边的空格或指定字符                               |
# str.rstrip([x])                | 截掉字符串右边的空格或指定字符                               |
print("rstrip","--->"+"  A  B  C  ".rstrip()+"<-----")
# str.removeprefix()             | 截掉字符串指定前缀                                           |

print("__username".removeprefix("__"))
# str.removesuffix()             | 截掉字符串指定后缀                                           |
print("pwd__".removesuffix("__"))
# str.upper()                    | 将所有字符转为大写                                           |

print("中国HELLOworld".upper())


# str.lower()                    | 将所有字符转为小写                                           |
print("中国HELLOworld".lower())
# str.swapcase()                 | 反转字符串中字母大小写                                       |
print("HelloWorld".swapcase())
# str.capitalize()               | 将字符串第一个字母变为大写，其他字母变为小写                 |
print("username".capitalize())
# str.title()                    | 将字符串每个单词首字母大写                                   |
print("bob jim marry".title())
# len(str)                       | 返回字符串长度                                               |
# max(str)                       | 返回字符串中最大值                                           |
# min(str)                       | 返回字符串中最小值                                           |
# str.find(x[,start][,end])      | 返回字符串中第一个x的索引值，不存在则`返回-1`，可指定字符串开始结束范围 |
print("find","HelloWorld".find("zz"))
print("find","HelloWorld".find("l"))
# str.rfind(x[,start][,end])     | 与find()类似，从右边开始查找                                 |
print("rfind","HelloWorld".rfind("l"))
print("rfind","HelloWorld".rfind("lz"))
# str.index(x[,start][,end])     | 返回字符串中第一个x的索引值，不存在则`报错`，可指定字符串开始结束范围 |
# print("index",'HelloWorld'.index('lz'))

# str.rindex(x[,start][,end])    | 与index()类似，从右边开始查找                                |
# str.count(x[,start][,end])     | 返回字符串中x的个数，可指定字符串开始结束范围                |
# str.startswith(x[,start][,end])| 检查字符串是否以x开头，可指定字符串开始结束范围              |

print("startswith","HelloWorld".startswith("H2"))

# str.endswith(x[,start][,end])  | 检查字符串是否以x结尾，可指定字符串开始结束范围              |
# str.isspace()                  | 检查字符串是否非空且只包含空白                               |

print("isspace","  A".isspace())