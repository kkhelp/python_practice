"""
函数的说明文档: 函数下 """ """

函数的注解: 语法约束  
"""


list1=[1,2,3,4,5]

print(max(list1))


def get_sum(a,b):
    """
    求和的函数
    :param a: 第一个加数
    :param b: 第二个加数
    :return: 和
    """
    return a+b



sum = get_sum(1,2)
sum = get_sum("AA","BB")
print(sum)
print("-----------------------")


def show_info(a:int,b:"品种",c:str,d:[1,2,3,4])->int:
    print(f"{a=}, {b=}, {c=}, {d=}")


show_info("安琪拉",2,3,4)


#查看注解
print(show_info.__annotations__)
