"""
@Author:志哥
@Date:2026/12/1 17:09
@Desc:

字符集: 每一个字符都有一个数字对应  最开始的字符集 ascii
       'A'  65  'a'  97  '0'  48
字符编码: 将对应的数字转为二进制的数字方式
    gbk:    一个汉字 两个字节
    utf-8:  一个汉字 三个字节
"""
# todo 编码
# result = "中国".encode()
result = "中国".encode("gbk")

#print(result,type(result)) # bytes
# for e in result:
#     print(e)

# 解码
print(result.decode('gbk')) # 中国


# 获取字符对应的编码值
print(ord('A'))
# 获取编码值背后的字符
print(chr(67))

