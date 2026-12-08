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

'''
1.键盘输入一个分数 判断等级  match case
   90~100 A
   80~89  B  80 81 82 83 .... 89 B
   70~79  C  70 71 72 73 .... 79 C
   60~69  D
   <60    E
   分数 99 等级是 A
'''
'''
score = int(input("请您输入分数:"))

if 0<=score<=100:

    match score//10: # 99
        case 9|10:
            level="A"
        case 8:
            level="B"
        case 7:
            level="C"
        case 6:
            level="D"
        case _:
            level="E"


    print(f"分数是:{score},等级是:{level}")
else:
    print(f"分数{score}有误,请重新输入")


'''

'''
match score:
    case n1 if n1 >= 90:
        # print(f"分数是:{score},等级是A")
        levle="A"
    case n2 if n2 >= 80:
        # print(f"分数是:{score},等级是B")
        levle = "B"
    case n3 if n3 >= 70:
        # print(f"分数是:{score},等级是C")
        levle = "C"

    case n4 if n4 >= 60:
        # print(f"分数是:{score},等级是D")
        levle = "D"
    case _:
        # print(f"分数是:{score},等级是E")
        levle = "E"

print(f"分数是:{score},等级是:{levle}")
'''

'''
2.键盘输入一个年份 输入一个月份 输出 当月有多少天
    1  3  5 7 8 10 12  31
    4  6   9 11  30
    2
    请您输入一个年份:2000
    请您输入一个月份:2
    2000年2月有29天
    
    1.获取年份和月份
    2.对月份进行判断
      如果是2月考虑平年和闰年
'''
# 1.获取年份和月份
year = int(input("请您输入年份:"))
month = int(input("请您输入月份:"))

match month:
    case 1 | 3 | 5 | 7 | 8 | 10 | 12:
        day = 31
    case 4 | 6 | 9 | 11:
        day = 30
    case 2:
        # if year % 400 == 0 or year % 4 == 0 and year % 100 != 0:
        #     day = 29
        # else:
        #     day = 28
        day = 29 if year % 400 == 0 or year % 4 == 0 and year % 100 != 0 else 28

    case _:
        day = "月份有误"

print(f"{year}年{month}月有{day}天")
