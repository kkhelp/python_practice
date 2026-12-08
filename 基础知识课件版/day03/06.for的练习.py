"""
1. 获取三位数中的水仙花数
   153=1^3+5^3+3^3
      =1+125+27
      =153

2.输出1~200内所有的数
  1
  2
  3 foo
  4
  5 baz
  6 foo
  7 biz
  ....
  15 foo baz
  ...
  21 foo biz
  ...
  35 baz biz
  ....
  105 foo baz biz

"""

'''
1. 获取三位数中的水仙花数 100-999
   153=1^3+5^3+3^3
      =1+125+27
      =153


for i in range(100, 1000):  # 153
    # 获取三位数的每一位
    bai = i // 100
    shi = i // 10 % 10
    ge = i % 10
    # 获取每一位的立方和
    sum = bai ** 3 + shi ** 3 + ge ** 3
    if sum == i:
        print(i)
'''
'''
2.输出1~200内所有的数
  1
  2
  3 foo
  4
  5 baz
  6 foo
  7 biz
  ....
  15 foo baz
  ...
  21 foo biz
  ...
  35 baz biz
  ....
  105 foo baz biz
'''
# 1~200内所有的数


# 解法3

for i in range(1, 201):  # 105
    message = ""
    if i % 3 == 0:
        message = " foo "

    if i % 5 == 0:
        message += " bar "

    if i % 7 == 0:
        message += " biz "
    print(i, message)

'''
#解法2

for i in range(1,201):
    #打印数字
    print(i,end="")
    #打印字母
    if i%3==0:
        print(" foo ",end="")
    if i%5==0:
        print(" baz ",end="")
    if i%7==0:
        print(" biz ",end="")

    #换行
    print()


'''

'''
#解法1
for i in range(1, 201):
    # 输出数字
    print(i, end=" ")
    # 输出字母
    if i % 3 == 0 and i % 5 == 0 and i % 7 == 0:
        print(" foo baz biz ", end="")
    elif i % 3 == 0 and i % 5 == 0:
        print(" foo baz ", end="")
    elif i % 3 == 0 and i % 7 == 0:
        print(" foo biz ", end="")
    elif i % 5 == 0 and i % 7 == 0:
        print(" baz biz ", end="")
    elif i % 3 == 0:
        print(" foo ", end="")
    elif i % 5 == 0:
        print(" baz ", end="")
    elif i % 7 == 0:
        print(" biz ", end="")

    # 换行
    print()
'''

