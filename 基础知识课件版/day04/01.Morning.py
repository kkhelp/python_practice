"""
1.break  continue  pass 有什么作用

2.输出2~100内质数

3.附加  可乐3元一瓶 一个瓶子换1块钱 20元最多买几瓶可乐
  总钱数 单价 单次购买的瓶子数 剩余钱数
  思路: 1.一次买一瓶
       2.一次购买当前钱数的最多瓶子数

"""
'''
2.输出2~100内质数

#判断一个数是否为质数
num=9

# for i in range(2,num//2+1):# 一个数的约数最大到它的一半
for i in range(2,int(num**0.5) +1):# 只需要找到开平方即可
    if num%i==0:
        print(f"{num}不是质数")
        break

else:
    print(num)



print(9**0.5)


# 获取 2~100内所有的数
for i in range(2,101):
    #对每一个数进行判断 是否为质数
    # 获取 1和本身之外的约数范围
    for j in range(2,i):
        if i%j==0:
            break
    else:
        print(i)

'''
'''
3.附加  可乐3元一瓶 一个瓶子换1块钱 20元最多买几瓶可乐
  总钱数 单价 单次购买的瓶子数 剩余钱数
  思路: 1.一次买一瓶
        2.一次购买当前钱数的最多瓶子数

总钱数 单价 单次购买的瓶子数 剩余钱数
  20   3       6          2
   8   3       2          2
   4   3       1          1
   2   3   


#总钱数
money=20
#单价
price=3
#定义变量记录总瓶子数
count=0
while money>=price:# 总价数>=单价 可以一直买
    # 单次购买的可乐数
    coke=money//price
    #将每一次购买的可乐进行汇总
    count+=coke
    # 剩余钱数
    balance = money%price
    #更改总钱数 = 单次购买的可乐数 + 剩余钱数
    money=coke+balance


print(f"一共买了{count}瓶可乐")

'''

'''
一次只买一瓶 

总钱数 单价 单次购买的瓶子数 剩余钱数
 20    3        1         17
 18    3        1         15
 16    3        1         13
 14    3        1         11
 .....
 
'''
# 总钱数
money = 20
# 单价
price = 3
# 总数量
count = 0

while money >= price:
    # 进入循环代表可以购买一瓶可乐
    count += 1
    # 更改总钱数
    money = money - 3 + 1

print(f"买了{count}瓶可乐")

print('--------------------------------')

i = 1
while i <= 5:
    if i == 3:
        break
    print("杨幂yyds", i)

    i += 1

else:
    print("哈哈哈")


r = "ABC".encode()
print(r,type(r))


