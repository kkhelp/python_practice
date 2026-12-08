"""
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
  3.长得 帅  字符串

  三个都满足 一定要嫁
  满足一个  比上不足比下有余 嫁
  都不满足 不嫁
"""

'''
# 0.键盘输入一个数 判断是否能被3整除或者个位是3

num = int(input("请您输入一个数:"))

if num%3==0 or num%10==3:
    print(f"{num}满足要求")
else:
    print(f"{num}不满足要求")
    
print("满足" if num%3==0 or num%10==3 else "不满足")    
    
'''

'''
1.键盘输入一个分数 判断分数等级
  [0,100]
  90~100  A
  80~89   B
  70~79   C
  60~69   D
  <60     E
  
双段校验
score = int(input("请您输入一个分数:"))

# 对分数范围进行判断 如果在[0-100] 才进行等级校验 否则进行错误的提示

if 0 <= score <= 100:
    if 60 <= score <= 69:
        print("D")
    elif 80 <= score <= 89:
        print("B")
    elif 70 <= score <= 79:
        print("C")
    elif 90 <= score <= 100:
        print("A")
    else:
        print("E")
else:
    print(f"{score} 分数有误 不能进行等级判断")
    
  
单段判断:  

score = int(input("请您输入一个分数:"))

if 0 <= score <= 100:

    if score>=90:
        print("A")
    elif score>=80:
        print("B")
    elif score>=70:
        print("C")
    elif score>=60:
        print("D")
    else:
        print("E")
else:
    print(f"{score} 有问题 不能进行等级判断")      
'''

'''
2.女方家长嫁女儿 条件
  1.身高 180cm 及其以上 整数
  2.财富 1千万以上 小数 1.1 1.1千万
  3.长得 帅  字符串
  三个都满足 一定要嫁
  满足一个  比上不足比下有余 嫁
  都不满足 不嫁


1.准备数据

2.对数据进行判断 并输出结果
'''
# 1.准备数据

height = int(input("请您输入身高(cm):"))
money = float(input("请您输入财富(千万):"))
handsome = input("帅否:")

if height >= 180 and money >= 1.0 and handsome == '帅':
    print("一定要嫁给你!!")
elif height >= 180 or money >= 1.0 or handsome == '帅':
    print("比上不足比下有余 嫁")
else:
    print("不嫁!!!")

print("GameOver")
