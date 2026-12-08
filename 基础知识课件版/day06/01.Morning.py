"""
0.参数的传递形式有哪几种? 使用时有什么注意点
  位置参数
  关键字参数
  默认值参数
  可变参数:
      位置可变: *形参
      关键字可变: **形参
  强制使用位置或关键字:
    强制使用位置 /  前面
    强制使用关键字 * 后面

  解包传参:
      * 列表 元组  集合:集合无序
      ** 字典



1.创建一个集合，包含数字 1 到 5 。再创建一个字典，键为集合中的数字，值为该数字的立方。

2.定义一个函数 cal，它接受两个整数参数 a 和 b，返回这两个数的商和余数，
  如果a 或 b 不是整数 直接返回 None
  并调用该函数计算 15和4的商和余数。如果b为0，则商和余数为 None

3.定义一个函数 greet，它接受一个字符串参数 name，并且有一个默认参数 message，默认值为 "Hello"，函数功能是打印出问候语，如 "Hello, Alice"。
  调用该函数时，分别传入和不传入 message 参数进行测试。

4.定义一个函数 find_all_even，它接受任意数量的整数参数，返回所有参数中的偶数。例如调用 find_all_even(1, 2, 3, 4, 5) 应返回 [2,4]。

"""
'''
1.创建一个集合，包含数字 1 到 5 。再创建一个字典，键为集合中的数字，值为该数字的立方。
# s1={1,2,3,4,5}
s1 = {i for i in range(1, 6)}
print(s1)

d1 = {i: i ** 3 for i in s1}
print(d1)
'''

'''
2.定义一个函数 cal，它接受两个整数参数 a 和 b，返回这两个数的商和余数，
  如果a 或 b 不是整数 直接返回 None
  并调用该函数计算 15和4的商和余数。如果b为0，则商和余数为 None



def cal(a,b):
    # 如果a 或 b 不是整数 直接返回 None
    if not isinstance(a,int) or not isinstance(b,int):
        return None

    if b==0:
        return  # 默认返回None
    return a/b,a%b


# print(isinstance(10,int))
# print(isinstance("A",int))
# print(isinstance(3.14,int))

print(cal(15,4))
print(cal(15,4.0))
print(cal(15,0),"<------")
'''

'''
3.定义一个函数 greet，它接受一个字符串参数 name，并且有一个默认参数 message，默认值为 "Hello"，函数功能是打印出问候语，如 "Hello, Alice"。
  调用该函数时，分别传入和不传入 message 参数进行测试。



def greet(name,message="Hello"):
    print(message,name)

greet("Alice")
greet("Bob","你好")
'''

'''
4.定义一个函数 find_all_even，它接受任意数量的整数参数，返回所有参数中的偶数。例如调用 find_all_even(1, 2, 3, 4, 5) 应返回 [2,4]。


'''


def find_all_even(*nums):
    '''
    1.nums底层存储时元组
    2.定义一个列表
    3.对元组进行遍历 筛选偶数
    4.添加到列表内
    5.返回列表
    '''
    # list1=[]
    # for num in nums:
    #     if num % 2 == 0:
    #         list1.append(num)
    #
    # return list1
    # list1=[i for i in nums if i %2==0]
    # return list1
    return [i for i in nums if i % 2 == 0]


r = find_all_even(1, 2, 3, 4, 5, 6, 7)
print(r)


def func1(*a, **b):
    pass


def func2(a, b):
    pass


list1 = [1, 2]

func2(list1[0], list1[1])
func2(*list1)




