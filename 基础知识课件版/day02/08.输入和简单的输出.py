"""
@Author:志哥
@Date:2026/12/2 14:32
@Desc:
输入: 自定义输入的数据
  input("提示语句") 结果是str 类型
输出:
    简单输出: print(*args,sep,end)
               *args:可以接收多个数据
               sep:分割符 默认是 空格 ' '
               end:结尾符 默认 \n
    格式化输出:
"""

# num1=33
# num2=66
# print("较大值",num1 if num1 > num2 else num2)

print("-------------------print----------------------")
print("Hello World")
print("安琪拉","李白","杜甫")
print("安琪拉","李白","杜甫",sep='---')
print("-----------------\n")
print("安琪拉","李白","杜甫",sep='---',end='')
print("王安石","李商隐","辛弃疾",sep='---',end='')



print("-------------------input----------------------")

num = input("请您输入一个数字:")
print(num,type(num))
print(int(num)+1)




