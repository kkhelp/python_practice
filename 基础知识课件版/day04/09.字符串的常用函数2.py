print("ABC".center(20))
print("ABC".center(20,'x'))

# str.isalnum()                 | 检查字符串是否非空且只包含字母(英文字母+汉字)和数字          |
print("isalnum","ABC".isalnum())
print("isalnum","ABC你好".isalnum())
print("isalnum","ABC你好123,".isalnum())

# | ----------------------------------- | ------------------------------------------------------------ |
# str.isalpha()                 | 检查字符串是否非空且只包含字母(英文字母+汉字)                |
print("isalpha","ABC".isalpha())
print("isalpha","ABC123".isalpha())
print("isalpha","ABC李白".isalpha())

# str.isascii()                 | 检查字符串是否只包含ASCII字符，空字符串也是ASCII             |
print("isascii","abc".isascii())
print("isascii","abc123".isascii())
print("isascii","abc123,".isascii())


# str.isdecimal()               | 检查字符串是否非空且只包含十进制字符                         |
# str.isdigit()                 | 检查字符串是否非空且只包含数字(普通数字 `0-9`、上标数字（如 `⁹`）、下标数字) |
# str.isnumeric()               | 检查字符串是否非空且只包含数值字符
print("-------------isdecimal-----------------")
print("10".isdecimal())
print("10".isdigit())
print("10".isnumeric())
print("-------------isdigit-----------------")
print("³".isdecimal())
print("³".isdigit())
print("³".isnumeric())
print("-------------isnumeric-----------------")
print("Ⅵ".isdecimal())
print("Ⅵ".isdigit())
print("Ⅵ".isnumeric())

# str.isidentifier()            | 检查字符串是否是有效的标识符                                 |
print("isidentifier","num2".isidentifier())
print("isidentifier","3num2".isidentifier())
# str.isupper()                 | 检查字符串中是否包含至少一个区分大小写的字符，且所有这些(区分大小写的)字符都是大写 |

print("isupper","HELLO".isupper())
# str.islower()                 | 检查字符串中是否包含至少一个区分大小写的字符，且所有这些(区分大小写的)字符都是小写 |

# str.isprintable()             | 检查字符串是否可打印(部分转义字符不能打印)                   |

print("isprintable","ABC".isprintable())
print("isprintable","AB\tC".isprintable())


# str.istitle()                 | 检查字符串是否非空且符合title格式                            |

print("istitle","Abc".istitle())

# str.maketrans(str1,str2[,str3])** | 生成翻译表供translate()使用。如果只传一个参数，它必须是将Unicode序号（整数）或字符映射到Unicode序号、字符串或None的字典。然后，字符键将转换为序数。如果传两个参数，需要str1和str2为等长的字符串，并且在生成的字典中，str1中的每个字符都将映射到str2中相同位置的字符。如果有第三个参数，它必须是一个字符串，其字符将在结果中映射到None   str.maketrans(要换的, 换成啥, 要删的) |
# str.translate()               | 使用给定的翻译表替换字符串中的每个字符                       |


table = str.maketrans("天气不错","可以交易")

print("今天天天气不错".translate(table))

