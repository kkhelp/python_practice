"""
@Author: 匿名用户
@Date: 2026/12/7 20:06
@Desc: 算法
"""
# 累加
def sum_suanfa(start: int = 1, stop: int = 100) -> int|float:
    return (start + stop) * (stop - start + 1) / 2

# print(sum_suanfa(5, 203))

"""
算法时间复杂度
如何计算算法的时间复杂度？
大O阶描述算法时间复杂度
O(1)常数阶、O(n)、O(n^2)、O(n^3)、O(logn)、O(n!)、O(n^n)
"""