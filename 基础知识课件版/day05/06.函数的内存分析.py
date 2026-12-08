"""
python:万事万物都是对象
引用: 地址值

栈: 执行函数 就会在栈中开辟空间
堆: 对象

传递的是不可变数据: 传递的是值的副本
传递的是可变数据: 传递的是本身

函数的内存分析:

"""


# 函数的声明
def get_sum(a, b):
    sum = a + b
    return sum


result = get_sum(20, 30)

print("result", result)  # 50

print(type(get_sum))  # function

print("--------------------------函数参数传递字符串数据----------------------------------")


def change_value(msg):
    msg = "安琪拉"
    print("函数调用中 msg = ", msg)


msg = "米莱迪"
print("函数调用前msg =", msg)
change_value(msg)
print("函数调用后msg =", msg)

print("--------------------------函数参数传递数字数据----------------------------------")



def swap(m,n):
    m,n=n,m
    print(f"函数调用中:{m=},{n=}")


m,n=10,20

print(f"函数调用前:{m=},{n=}")

swap(m,n)

print(f"函数调用后:{m=},{n=}")

print("--------------------------函数参数传递列表----------------------------------")

def swap_list(lst):
    # lst=["李白",'杜甫','王安石']
    lst[0]="迪丽热巴"
    print("函数调用中:",lst)



list1=["杨幂","范冰冰","吴亦凡"]

print("函数调用前:",list1)

swap_list(list1)
print("函数调用后:",list1)


print(id(swap_list))


print("--------------------------函数参数传递列表拷贝----------------------------------")
import copy

def swap_list2(lst):
    # lst=["李白",'杜甫','王安石']
    lst[0]="迪丽热巴"
    print("函数调用中:",lst)



list1=["杨幂","范冰冰","吴亦凡"]

print("函数调用前:",list1)

swap_list2(copy.copy(list1))
print("函数调用后:",list1)








