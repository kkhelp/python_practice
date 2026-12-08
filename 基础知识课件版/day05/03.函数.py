"""
函数: 对功能封装 实现代码的复用
    接触过的函数:
            len() max() min() sum()  "aaa".upper()

            len(l1) len(s1)  len(d1) len(t1)
函数的语法:
    声明:
        def 函数名([参数|形参列表]):
            函数体
            [return]

    参数|形参列表:



    调用:
        函数名([实参])

    注意:
       1.函数 要先声明 再调用
       2.函数内部可以再声明函数

"""


print("--------------------函数的作用-------------------------")


def love_yangmi(count):
    for i in range(count):
        print("杨幂 yyds",i+1)


# for i in range(10):
#     print("杨幂 yyds",i+1)

love_yangmi(10)

print("-------")
# for i in range(5):
#     print("杨幂 yyds",i+1)
love_yangmi(5)
print("-------")
# for i in range(20):
#     print("杨幂 yyds",i+1)

love_yangmi(20)

print("--------------------函数的声明和调用-------------------------")
'''
    声明:
        def 函数名([参数|形参列表]):
            函数体
            [return]
    调用:
        函数名([实参])
'''
#函数的声明
def hello():
    print("HelloWorld")

#函数的调用
hello()
hello()
print("------------------")



#函数的声明
def print_message():
    print("HelloMessage......")

# 调用
print_message()

print("------------")

def func1():
    print("func1...")

    def func2():
        print("func2...")

    func2()



func1()





