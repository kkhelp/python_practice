"""
@Author: 匿名用户
@Date: 2026/12/5 8:31
@Desc: day04


1.break  continue  pass 有什么作用
break 跳出当前整个循环；
continue 跳过当前循环语句到下一个循环语句
pass 占位，暂时不想写逻辑，但又不想执行报错时使用
2.输出2~100内质数
质数的约数只有 1 和 它本身，且质数一定是奇数
3.附加  可乐3元一瓶 一个瓶子换1块钱 20元最多买几瓶可乐
  总钱数 单价 单次购买的瓶子数 剩余钱数
  思路: 1.一次买一瓶
       2.一次购买当前钱数的最多瓶子数
"""
import math
# 输出2~100内质数
print(2, end=", ")
for n in range(1,101, 2):
    if n == 1: continue
    for i in range(2, int(math.sqrt(n) + 1)):
        if n % i == 0:
            break
    else:
        print(n, end=", ")
print("")
"""
可乐3元一瓶 一个瓶子换1块钱 20元最多买几瓶可乐
初始能买 6 瓶，剩 2 元 --》瓶子换 6 元，剩 8 元 --》第二次买 2 瓶，剩 2元 --》
第三次换钱合计 4 元，买 1 瓶，剩 1 元 --》换钱后剩 2 元，不够买可乐，结束。
总计购买可乐：6 + 2 + 1 = 9 瓶
20 6 2
 8 2 2
 4 1 1
 2 0 0
--------
   9
"""
def mai_kele(mai):
    # a = mai // 3 # 原始钱可买瓶数
    # b = mai % 3 # 原始钱买完剩余的钱
    # mai = a + b # 瓶子换钱+剩下的钱
    # 循环执行上述，直到 mai 小于3
    num = 0
    while mai >= 3:
        a = mai // 3
        b = mai % 3
        num += a
        mai = a + b
    return num
print(mai_kele(50))

m = 50
p = (m - 1) // 2
print(p)
