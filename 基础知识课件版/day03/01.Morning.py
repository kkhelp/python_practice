"""
0. ==  和 is 的区别
   ==: 内容是否一样
   is:地址是否一样
1.赋值运算符有哪些
  +=
  -=
  *=
  /=
  %=

  :=
0.将十进制数 25 转换为二进制数，结果是多少？
  1.手动计算
  2.bin()

1.定义三个变量 名字 年龄 身高1.723 使用格式化输出 身高保留两位小数

2.模拟用户登录验证，获取键盘上的输入，如果用户名root,密码是123456，提示登录成功，否则提示登录失败

3.键盘获取三个整数值 筛选出最小值

4.键盘输入一个年份 判断是否为闰年

"""
print(bin(25))

name = "王安石"
age = 30
height = 1.723

print("方式一:姓名:%s,年龄:%d,身高:%f" % (name, age, height))
print("方式一:姓名:%s,年龄:%d,身高:%.2f" % (name, age, height))

print("方式二:姓名:{},年龄:{},身高:{}".format(name, age, height))
print("方式二:姓名:{},年龄:{},身高:{:.2f}".format(name, age, height))

print(f'方式三:姓名:{name},年龄:{age},身高:{height}')
print(f'方式三:姓名:{name},年龄:{age},身高:{height:.2f}')
print(f'方式三:姓名:{name:*>10},年龄:{age:^10},身高:{height:.2f}')

print("----------------")
'''
2.模拟用户登录验证，获取键盘上的输入，如果用户名root,密码是123456，提示登录成功，否则提示登录失败

# 1.获取用户输入的数据
username = input("请您输入用户名:")
pwd = int(input("请您输入密码:"))

# if username=="root" and pwd==123456:
#     print("登录成功")
# else:
#     print("登录失败")
result = "登录成功" if username == 'root' and pwd == 123456 else '登录失败'
print(result)
'''

'''
3.键盘获取三个整数值 筛选出最小值

n1 = int(input("请您输入整数值1:"))
n2 = int(input("请您输入整数值2:"))
n3 = int(input("请您输入整数值3:"))

# if n1 < n2 and n1 < n3:
#     print(f"最小值是:{n1}")
# elif n2 < n1 and n2 < n3:
#     print(f"最小值是:{n2}")
# else:
#     print(f"最小值是:{n3}")

reuslt = n1 if n1<n2 and n1 <n3 else (n2 if n2 < n3 else n3)
print(f"三个整数{n1,n2,n3},最小值是:{reuslt}")

'''
# 4.键盘输入一个年份 判断是否为闰年

year=int(input("请您输入一个年份:"))


if year%400==0 or year%4==0 and year%100!=0:
    print(f"{year}是闰年")

else:
    print(f"{year}不是闰年")












