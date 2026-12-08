"""
字符串的特点:
    有序
    不可变
    可以重复
创建字符串:
    单引号
    双引号
    三个引号

"""

print("------------容器的通用操作--------------")
s1="HelloWorld"
print("in","l" in s1)

print("len",len(s1))
print(max("ABC"))
print(min("ABC"))
# print(sum("ABC")) # 必须是数值类型
print("------------序列的通用操作--------------")
s2="HelloWorld"
print("s2[0]",s2[0])
print("s2[-1]",s2[-1])

# 获取指定元素第一次出现的下标
print(s2.index('l'))

print(s2.count('l'))# 3

print(s2*3) # HelloWorldHelloWorldHelloWorld
print("ABC"+"DEF")

print("s2",s2,id(s2))
r=s2+"DEF"
print("r",r,id(r))

print(s2[2:5])
print(s2[::-1])

print("------------遍历 下标--------------")
s3="HelloWorld"

for index in range(len(s3)):
    print(s3[index])

print("------------直接 遍历--------------")

for e in s3:
    print(e)


print("------------下标和元素--------------")

for i,v in enumerate(s3):
    print(i,v)


































