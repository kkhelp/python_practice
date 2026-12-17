"""
@Author: 匿名用户
@Date: 2026/12/5 8:23
@Desc: 常见容器类型概述
常见的容器类型有：
列表list、tuple元组、字符串str、字典dict、集合set、字节数组bytearray、范围range
"""
from 基础知识.Python函数 import custom_defs

"""
容器的通用操作
    判断元素x是否存在容器中：x in container
    获取容器的长度（容器的元素个数）len(container)
    遍历容器
    查找容器最大值max()，查找容器最小资min()
    容器元素值求和sum()，要求元素都是数值类型
"""

lt1 = custom_defs.get_random_numbers()
print(lt1)
# 判断元素x是否存在容器中：x in container
print(100 in lt1)
# 获取容器的长度
print(len(lt1))
# 查找容器最大值max()，查找容器最小资min()
print(max(lt1))
print(min(lt1))
# 容器元素值求和sum()，要求元素都是数值类型
print(sum(lt1))
# 遍历容器
# 方式一
for i in range(len(lt1)):
    print(lt1[i], end=",")
print()
# 方式二
for val in lt1:
    print(val, end=",")
print()
# 方式三
for idx, val in enumerate(lt1):
    print(f"lt1[{idx}]={val}", end=",")
print()