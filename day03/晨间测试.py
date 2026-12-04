"""
@Author: 匿名用户
@Date: 2026/12/4 8:31
@Desc:
0. ==  和 is 的区别
    ==比较数值；
    is判断地址值是否相同
1.赋值运算符有哪些
    = += -= *= /= //= %= **= ...
0.将十进制数 25 转换为二进制数，结果是多少？
    0 2 4 8 16  11001
1.定义三个变量 名字 年龄 身高1.723 使用格式化输出 身高保留两位小数

2.模拟用户登录验证，获取键盘上的输入，如果用户名root,密码是123456，提示登录成功，否则提示登录失败

3.键盘获取三个整数值 筛选出最小值

4.键盘输入一个年份 判断是否为闰年
"""
# print()

# c_name, c_age, c_height = "张三", 18, 1.723
# print(f"姓名：{c_name}，年龄：{c_age}，身高：{c_height:.2f}")

# user_name = input("请输入您的用户名：")
# user_password = input("请输入您的密码：")
# if user_name == "root" and user_password == "123456":
#     print("登录成功")
# else:
#     print("登录失败")

# int1 = int(input("请输入第一个整数："))
# int2 = int(input("请输入第二个整数："))
# int3 = int(input("请输入第三个整数："))
# int1 = int1 if int1 < int2 else int2
# int1 = int1 if int1 < int3 else int3
# print(f"最小整数是：{int1}")

# input_year = int(input("请输入一个年份："))
# if input_year % 4 == 0 and input_year % 100 != 0 or input_year % 400 == 0:
#     print(f"{input_year}是闰年")
# else:
#     print(f"{input_year}不是闰年")