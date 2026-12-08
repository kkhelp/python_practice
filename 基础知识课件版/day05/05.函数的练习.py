"""
1.定义一个打印矩形的函数接收两个参数 行,列
   2 3 打印 2 行3列矩形 *****
   3 5 打印 3行 5列的矩形

2.定义一个函数 接收一个数 判断是否能被3整除 如果可以 返回 true 否则返回false

3.定义一个函数 判断是否为质数 是 返回true  不是返回 false
"""
'''
1.定义一个打印矩形的函数接收两个参数 行,列
   2 3 打印 2 行3列矩形 *****
   3 5 打印 3行 5列的矩形

'''


def print_rectangle(row, col):
    for i in range(row):
        for j in range(col):
            print("*", end="")
        print()


print_rectangle(2, 3)
print_rectangle(3, 5)

print("-------------------")
'''
2.定义一个函数 接收一个数 判断是否能被3整除 如果可以 返回 true 否则返回false
'''


def is_three(num):
    # if num %3==0:
    #     return True
    # else:
    #     return False
    return num % 3 == 0


print(is_three(12))
print(is_three(13))
print("-------------------")
'''
3.定义一个函数 判断是否为质数 是 返回true  不是返回 false

质数: 除了1和本身不再有其它约数  2

10
2 3 4 5 6 7 8 9
7
2 3 4 5 6

'''

def is_primenum(num):
    #获取 num 除了 1和本身之外的约数范围
    # for i in range(2,num):
    for i in range(2,int(num**0.5)+1):
        if num%i==0:
            return False

    #循环结束 没有发现可以整除的数 则此数是质数
    return True


result = is_primenum(9)

print(result)
