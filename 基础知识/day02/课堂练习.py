"""
@Author: 匿名用户
@Date: 2026/12/2 16:43
@Desc:
0.键盘输入一个数 判断是否能被3整除或者个位是3

1.键盘输入一个分数 判断分数等级
  [0,100]
  90~100  A
  80~89   B
  70~79   C
  60~69   D
  <60     E

2.女方家长嫁女儿 条件

  1.身高 180cm 及其以上 整数
  2.财富 1千万以上 小数 1.1 1.1千万
  3.长得 帅  布尔
  三个都满足 一定要嫁
  满足一个  比上不足比下有余 嫁
  都不满足 不嫁
"""
# p = int(input("请输入一个整数："))
# if p % 3 == 0 or p % 10 == 3:
#     print("该数能被3整除或者个位数是3")
# else:
#     print("nononono")

p = int(input("请输入你的分数[0, 100]："))
if 0 <= p < 60:
    print("你的成绩是E")
elif p < 70:
    print("你的成绩是D")
elif p < 80:
    print("你的成绩是C")
elif p < 90:
    print("你的成绩是B")
elif p <= 100:
    print("你的成绩是A")
else:
    print("成绩输入有误")

# h = int(input("请输入你的身高"))
# m = float(input("请输入你的财富"))
# s = bool(input("你是否长得帅"))
# if h < 180 and m < 1.0 and not s:
#     print("俺不中嘞")
# elif h >= 180 and m > 1.0 and s:
#     print("俺好稀罕你")
# else:
#     print("勉强中意")
# print(h, m, s)