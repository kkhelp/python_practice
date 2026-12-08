"""
递归: 函数自己调用自己
     解决问题的一种方案 将大问题拆分成小问题
    注意:
       1.有出口
       2.不断的向出口靠近
       3.递归深度默认是 1000

"""

'''
5~1的和 5+4+3+2+1

# print(5+4+3+2+1)
sum=0
for i in range(5,0,-1):
    sum+=i
print("sum",sum)
'''


def get_sum(num):
    if num==1:
        return 1
    return num+get_sum(num-1)


result = get_sum(100)
print("result = ",result)

print("------------------------------------")
#
# import sys
#  设置递归深度
# sys.setrecursionlimit(2000)
   #获取递归深度
# print(sys.getrecursionlimit())
#
# def a(n=1):
#     print(n)
#     a(n+1)
#
# a()
print("---------------斐波那契数列---------------------")
'''
1  2  3  4  5  6  7  8  9   10
1、1、2、3、5、8、13、21、34  55





第一个位置数 1
第二个位置数 1
从第三个位置开始: 前一个位置的值 + 前两个位置的值





1  2  3  4  5  6  7  8  9   10
1、1   

f(6)=f(5)+f(4)
     f(5)=f(4)+f(3)
          f(4)=2+1
               f(3)=f(2)+f(1) 2
          f(3)= =f(2)+f(1) 2   
          ...... 
          
     f(4)=f(3)+f(2)
          f(3)=f(2)+f(1)
          ...     
      
获取任意位置的斐波那契数
'''


def fb(pos):
    #第一个位置数 和第二个位置的值都是1
    if pos==1 or pos==2:
        return 1
    #从第三个位置开始: 前一个位置的值 + 前两个位置的值
    return fb(pos-1)+fb(pos-2)

# print(fb(1))
result=fb(5)
print(result)
















