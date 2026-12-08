"""
@Author:志哥
@Date:2026/12/4 15:46
@Desc:
循环: 满足特定条件 反复执行的代码结构
     解决重复性问题

for循环:  循环次数固定
    for 变量名 in 可迭代对象:
         变量名: 每循环一次可以获取可迭代对象中的一个值
         可迭代对象:数据容器
    range([start],stop,[step]):
        start: 开始  默认是0
        stop:  结束 范围 [start,stop)
        step: 步长  默认是1
                   如果是负数 会倒序

while循环: 循环次数不固定
    初始化条件
    while 循环条件:
        循环体
        迭代条件


嵌套循环: 将一个循环嵌套到另一个循环内
        外层循环: 控制行数  执行一次(领导)
        内层循环: 控制列数  执行一遍(员工)


注意:
   1.使用循环需要变量统计结果 变量的位置思考
       如果记录的是循环的总变化(循环结束才能获取最终结果)                          循环外
       如果记录的是循环的个体变化(循环的每一次结果都不一样)                        循环内

"""

'''
******
******
******
'''
# todo 外层循环控制行数
for i in range(3):
    #打印星星 内层循环控制列数
    for j in range(7):
        print("*",end="")
    #换行
    print()
print("GameOver")

#
# #第一行星星
# for i in range(6):
#     print("*",end="")
# #换行
# print()
#
# #第二行星星
# for i in range(6):
#     print("*",end="")
# #换行
# print()
#
# #第三行星星
# for i in range(6):
#     print("*",end="")
#
# print()
#

'''
                h   x
*               1   1
* *             2   2
* * *           3   3
* * * *         4   4    
* * * * *       5   5
* * * * * *     6   6   

x<=h

'''
# 由图可知 外层循环执行6次
for h in range(1,7): #[1,7)
    #打印星星
    for x in range(h):
        print("* ",end="")
    #换行
    print()
'''
                h   k   x
---********     1   3   8
--********      2   2   8
-********       3   1   8
********        4   0   8

h+k=4
  k=4-h

x=8  
'''
# 由图可知 外层循环执行4次
for h in range(1,5): #[1,5)
    #打印空格
    for k in range(4-h):
        print(" ",end="")
    #打印星星
    for x in range(8):
        print("*",end="")
    #换行
    print()
