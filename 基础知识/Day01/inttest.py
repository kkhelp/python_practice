"""
@Author: 17932
@Date: 2026/12/1 19:05
@Desc: 整型
"""

# int1 = 35 # 十进制
# int2 = 0b0101 # 二进制 0b
# int3 = 0o123 # 八进制 0o
# int4 = 0x11 # 十六进制 0x
# int5 = 10_0200_3000 # 位数太多可以使用下划线进行分割，不影响数据
# print(int1, int2, int3, int4, int5)
# print("==========================")
# 进制转换，将指定进制整型转换成十进制整型
# 第二个参数表示进制，要和第一个参数的进制匹配
# print(int("0b111", 0)) # 0 表示自动识别进制

# /、//、% 运算
# print(56 / 2) # 28.0 得到浮点型数据
# print(56 / -5) # -11.2 得到浮点型数据
# print(56 // 10) # 5 向下取整，舍弃小数部分
# print(56 // -10) # -6 向更小的负数取整
# print(56 % 5) # 1
# print(56 % -5) # -4

# print(bin(12)) # 转换成二进制
# print(oct(0xc23)) # 转换成八进制
# print(hex(56)) # 转换成十六进制
# print(format(55, 'o')) # 转换成八进制
# print(format(0o123, 'b')) # 转换成二进制
# print(format(0x123c)) # 转换成十进制
# print(0xca45.bit_length())

# my_name, my_age, my_height = "张三", 18, 182
# print(f"我的名字叫 {my_name}，今年{my_age}岁了，身高{my_height}cm")