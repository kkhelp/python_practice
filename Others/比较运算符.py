# bool1 = 1 != 2.0
# print(bool1, type(bool1))
# var1 = 'zaa'
# var2 = 'azzzzzzzzz'
# bool1 = var1 > var2
# print(bool1, type(bool1))
# var1 = bool(-12)
# print(var1, type(var1))
var1 = bin(25) # 十进制转二进制
var2 = oct(30) # 十进制转八进制
var3 = hex(25) # 十进制转十六进制
print(var1, var2, var3)
var4 = int('0b110101', 2) # 二进制转成十进制
var5 = int('0o1156', 8) # 八进制转成十进制
var6 = int('0x  11f5a', 16) # 八进制转成十进制
print(var4, var5, var6)