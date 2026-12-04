"""
@Author: 匿名用户
@Date: 2026/12/4 10:13
@Desc: 
"""
"""
1.键盘输入一个分数 判断等级  match case
   90~100 A
   80~89  B  80 81 82 83 .... 89 B
   70~79  C  70 71 72 73 .... 79 C
   60~69  D
   <60    E
   分数 99 等级是 A

2.键盘输入一个年份 输入一个月份 输出 当月有多少天
    1  3  5 7 8 10 12  31
    4  6   9 11  30
    2
    请您输入一个年份:2000
    请您输入一个月份:2

    2000年2月有29天
"""
# fen_shu = int(input("请输入您的分数："))
# match fen_shu:
#     case a if 100 >= a >= 90:
#         print("A")
#     case a if 80 >= a > 90:
#         print("B")
#     case a if 80 > a >= 70:
#         print("C")
#     case a if 70 > a >= 60:
#         print("D")
#     case a if 60 > a >= 0:
#         print("E")
#     case _:
#         print("no no no")

# year = int(input("请输入一个年份："))
# mot = int(input("请输入一个月份："))
# is_r = True if year % 4 == 0 and year % 100 != 0 or year % 400 == 0 else False
# match mot:
#     case 1|3|5|7|8|10|12: # 1  3  5 7 8 10 12  31
#         print("31天")
#     case 4|6|9|11: # 4  6   9 11  30
#         print("30天")
#     case 2 if is_r:
#         print("29天")
#     case 2 if not is_r:
#         print("28天")

# user_info = { "name": "Lily", "age": 18, "height": 1.68 }
# match user_info:
#     case

# num = 3
# match num:
#     case x if x > 1:
#         print(x, num)
#     case _:
#         print("aaa")
