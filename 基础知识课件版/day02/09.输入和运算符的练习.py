"""
@Author:志哥
@Date:2026/12/2 14:43
@Desc:

1.键盘输入一个四位数 获取四位数的每一位 求和
  1234
  1+2+3+4=10  //  %

2.键盘输入三个数   1 2 3
  使用if else 表达式 获取 最大值
  附加:
    使用一行 if else 实现

"""


'''
键盘输入一个四位数 获取四位数的每一位 求和
1.获取指定的四位数 转为整数
2. 获取 千位 百位 十位 个位
3.对每一位进行求和


# 1.获取指定的四位数 转为整数
num = int(input("请您输入四位数:")) # 1234
# 2. 获取 千位 百位 十位 个位
qian=num//1000
bai=num//100%10
shi=num//10%10
ge=num%10

sum=qian+bai+shi+ge
print("总和:",sum)
'''


'''
1.获取键盘输入的三个值
2.两个if else 表达式获取最大值

2.1 获取较大值
2.2 较大值和第三个值进行比较

#1.获取键盘输入的三个值
num1=int(input("请您输入第一个数:"))
num2=int(input("请您输入第二个数:"))
num3=int(input("请您输入第三个数:"))

# 2.两个if else 表达式获取最大值
# 2.1 获取较大值
temp_maxnum=num1 if num1>num2 else num2

# 2.2 较大值和第三个值进行比较

maxnum= num3 if num3>temp_maxnum else temp_maxnum

print("三个数的最大值是:",maxnum)
'''




# 使用一行 if else 实现
#1.获取键盘输入的三个值
num1=int(input("请您输入第一个数:"))
num2=int(input("请您输入第二个数:"))
num3=int(input("请您输入第三个数:"))



maxnum= num1 if num1>num2 and num1>num3 else num2 if num2>num3 else num3

print("最大值是:",maxnum)














