"""
@Author: 17932
@Date: 2026/12/1 20:13
@Desc: 
"""
import logging

# list1 = [12,56,86,45,64]
# print(12 not in list1)
# name = "张三"
# age = 18
# print(f"hello {name}, you are {age} years old")

# 键盘输入一个数 判断是否能被3整除或者个位是3
def is_num(num = None):
    num = input("请输入整数：")
    try:
        num = int(num)
        if num % 3 == 0 or num % 10 == 3:
            print("您输入的数字能被3整除或者个位是3")
        else:
            print("no!!!")
        return
    except ValueError as e:
        logging.exception(e) # 打印错误信息
        print("请重新输入一个整数。")
        is_num()
# is_num()


# num = input("请输入整数：")
# try:
#     num = int(num)
#     if num % 3 == 0 or num % 10 == 3:
#         print("您输入的数字能被3整除或者个位是3")
#     else:
#         print("no!!!")
# except ValueError:
#     print("请输入一个整数。")
# finally:
#     print("finally执行")

# 输入三个正整数 获取最大值
# str1 = input("请输入三个正整数，数与数之间以逗号分割：")


