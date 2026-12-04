"""
@Author: 17932
@Date: 2026/12/2 14:47
@Desc:

1.键盘输入一个四位数 获取四位数的每一位 求和
  1234
  1+2+3+4=10  //  %

2.键盘输入三个数   1 2 3
  使用if else 表达式 获取 最大值
  附加:
    使用一行 if else 实现

"""


# 判断传值是否int或者可以转化为int
def is_int(exp):
    try:
        if isinstance(exp, int): return True
        int(exp)
        return True
    except ValueError:
        return False


# s = input("请输入一个四位数整数：")
# if len(s) != 4:
#     raise ValueError("您输入的不是一个四位数")
# list1 = list(s)
# num = 0
# for i in list1:
#     num += int(i)
# print(f"输入的四位数各位数之和是 {num}")

# 定制，如果传参不能转成int，则重新获取
def is_int_reset(exp = '', tips = ''):
    tips = "请输入一个整数: " if tips == '' else tips
    if exp == '': return is_int_reset(input(tips))
    try:
        return int(exp)
    except ValueError:
        return is_int_reset(input(tips), "请重新输入合规整数：")

p1 = is_int_reset()
p2 = is_int_reset()
max = p1 if p1 > p2 else p2
p3 = is_int_reset()
max = p3 if p3 > max else max
print(f"三数中最大值是：{max}")

# list2 = []
# while len(list2) <= 2:
#     p = input("请输入一个数")
#     list2.append(p)
# list2.sort()
# print(list2[-1])