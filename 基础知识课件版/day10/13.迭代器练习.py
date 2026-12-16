"""
1. 自定义迭代器实现 获取任意个奇数

2. 自定义迭代器实现 获取任意个斐波那契数
    0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89
    a  b
       a  b
          a  b

    a,b=b,a+b

"""

#1. 自定义迭代器实现 获取任意个奇数

class MyOddIterator:
    def __init__(self, endcount):
        #奇数的最终数量
        self.endcount = endcount
        # 奇数开始的值
        self.start=1
        # 记录奇数的数量
        self.count=0
    def __iter__(self):
        #返回迭代器自身
        return self

    def __next__(self):
        v=self.start
        self.count+=1
        if self.count>self.endcount:
            raise StopIteration
        self.start+=2 # 1 3 5 7 9....
        return v


m1=MyOddIterator(5)

print(list(m1))

# while True:
#     try:
#         print(next(m1))
#     except StopIteration:
#         break

# for i in m1:
#     print(i)

'''
2. 自定义迭代器实现 获取任意个斐波那契数
   1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89
   a  b
      a  b
         a  b
    

    a,b=b,a+b

'''
class MyFbIterator:
    def __init__(self, endcount):
        self.endcount = endcount
        self.a=0
        self.b=1
        self.count=0
    def __iter__(self):
        return self

    def __next__(self):
        v=self.a
        self.count+=1
        if self.count>self.endcount:
            raise StopIteration

        self.a,self.b=self.b,self.a+self.b
        return v



m2=MyFbIterator(6)

for e in m2:
    print(e)
