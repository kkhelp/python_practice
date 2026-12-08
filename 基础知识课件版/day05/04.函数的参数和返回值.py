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
        形参: 函数的声明处  对实参的数量有约束
        实参: 函数的调用处

    函数的返回值: python函数无论如何都会返回一个值
        return 值: 函数会返回指定的一个值 return 下面代码不执行
        return 值1,值2: 函数会返回多个值 多个值会被封装到元组内  return 下面代码不执行
        return  ; 函数会返回None  return 下面代码不执行
        return None ; 函数会返回None  return 下面代码不执行
            不写reuturn 会返回None




    调用:
        函数名([实参])

    注意:
       1.函数 要先声明 再调用
       2.函数内部可以再声明函数
       3.函数执行完毕 回到函数的调用处

"""

# 定义一个函数 获取任意两个整数的和
# def get_sum():
#     m=10
#     n=20
#     print(m+n)

print("--------------形参和实参-----------------")


def get_sum(m, n):
    print("m=", m)
    print("n=", n)
    print(m + n)


get_sum(1, 2)  # 实参
print("----")
get_sum(33, 66)


def concat(str1, str2, str3, sep):
    print(str1 + sep + str2 + sep + str3)


# concat(100,"米莱迪","妲己",'-') # 发生问题

print("--------------返回值-1----------------")


def hello(m):
    print("hello", m)


print("AAAAA")

v = hello(3)

print("v=", v)

print("DDDDD")

print("-----")
# l1=[1,2,3]
# # v = len(l1)
# print("v=", v)
# for i in range(len(l1)):
#     print(l1[i])

print("----------------------返回值2--------")
'''
函数的返回值: python函数无论如何都会返回一个值
        return 值: 函数会返回指定的一个值 return 下面代码不执行
        return 值1,值2: 函数会返回多个值 多个值会被封装到元组内  return 下面代码不执行
        return  ; 函数会返回None  return 下面代码不执行
        不写return 函数执行完毕 会返回None
'''

def func1():
    print("AAAA")
    print("BBBB")
    print("CCCCC")


v1=func1()
print("v1:",v1)#不写return 函数执行完毕 会返回None
print("---func2--return 值: 函数会返回指定的一个值 return 下面代码不执行-")
def func2():
    print("AAAA")
    print("BBBB")
    return 666
    print("CCCCC")


v2=func2()
print("v2:",v2)


print("func3------return 值1,值2: 函数会返回多个值 多个值会被封装到元组内  return 下面代码不执行------------")

def func3():
    print("AAAA")
    print("BBBB")
    return 666,999,"安琪拉"
    print("CCCCC")

v3=func3()
print("v3:",v3)

print("------func4- return  ; 函数会返回None  return 下面代码不执行---")

def func4():
    print("AAAA")
    print("BBBB")
    return
    print("CCCCC")

v4=func4()
print("v4:",v4)

print("------------例子--------------")
'''
定义一个函数 判断是否为偶数 是返回True 不是返回False
'''

def iseven(num):
    # if num%2==0:
    #     return True
    # else:
    #     return False
    # return True if num % 2 == 0 else False
    return num % 2 == 0

f = iseven(9)
print("f=",f)

print(iseven(10))





