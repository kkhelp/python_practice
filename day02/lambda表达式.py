"""
@Author: 匿名用户
@Date: 2026/12/3 9:20
@Desc: 
"""
# lambda写法
seq = lambda x : x * x
# 上述写法等价于
def seq_def(x):
    return x * x
print(seq(10))
# lambda 多个参数
sum_lmd = lambda a, b : a + b
print(sum_lmd(10, 20))
# lambda 没有参数
constant_def = lambda : 99.99
print(constant_def())