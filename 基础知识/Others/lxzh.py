# 将指定数据类型转换成字符串
str1 = str(15)
str2 = str(15.6)
str3 = str(2.5e3)
print(str1, str2, str3)

# 将指定数据类型转换成整型
int1 = int('15')
int2 = int('  16   ') # 会自动去掉前后空格
# int3 = int(' 6 5  ') # 中间有空格会无法识别，转换失败
# int5 = int('哈哈123') # 无法转换非数字或数字与非数字的混合体
int4 = int(17.6) # 直接舍弃掉小数点，不会四舍五入
print(int1, int2, int4)

# 将指定数据类型转换成浮点型
float1 = float(15)
float2 = float(' 16.6 ') # 自定去除左右两边空格进行转换
# float3 = float(' 16 .6 ') # 中间有空格，转换失败报错
# float4 = float('hello123') # 无法转换
print(float1, float2)

# 将指定数据类型转换成布尔型
bool1 = bool(0) # False
bool2 = bool(1) # True
bool3 = bool('sagga') # True
bool4 = bool('') # False
bool5 = bool(-10) # True
bool6 = bool(12.6) # True
print(bool1, bool2, bool3, bool4, bool5, bool6)
