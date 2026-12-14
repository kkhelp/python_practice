"""
@Author: 匿名用户
@Date: 2026/12/12 15:08
@Desc: 练习01
"""
import random
import string
from collections import Counter, defaultdict

"""
题目要求：
1.编写一个函数，生成指定长度的随机验证码，要求：
    1. 验证码包含大写字母、小写字母和数字；
    2. 长度由用户输入指定（范围：4-8 位）；
    3. 确保每个验证码中至少包含 1 个大写字母、1 个小写字母和 1 个数字；
    4. 输出生成的验证码。
    5. 如果长度不符合要求 抛出一个自定义异常 CountError 对异常进行捕获

2.拿到结果后 获取每一个字符出现的次数    
"""
# string.ascii_letters 获取所有大小写字母
# string.ascii_lowercase 获取所有小写字母
# string.ascii_uppercase 获取所有大写字母
# string.digits 获取所有数字
# random.choice(seq) 从序列中随机获取一个元素
# random.choices(seq, w=None, k=n) 从序列中随机获取指定数量的元素
# random.shuffle(seq) 原地随机打乱序列元素
class CountError(Exception):
    pass
def get_yzm(length: int = 4) -> str:
    if not 4 <= length <= 8:
        raise CountError("长度不符合要求")
    str1 = string.ascii_lowercase
    str2 = string.ascii_uppercase
    str3 = string.digits
    # lst1 = []
    # for n in (str1, str2, str3):
    #     lst1.append(random.choice(n))
    lst1 = [random.choice(n) for n in (str1, str2, str3)]
    lst1 += random.choices(str1 + str2 + str3, k=length - 3)
    # lst1.extend(random.choices(str1 + str2 + str3, k=length - 3))
    random.shuffle(lst1)
    return "".join(lst1)
# def get_str_count(s):
#     ct = Counter(s) # 计数器
#     sd = defaultdict(int) # 默认字典，获取的键不存在时，创建并设置默认值为0
#     for e in ct.elements(): # 获取计数器中的元素
#         sd[e] += 1
#     return sd

# yzm1 = get_yzm(5)
# print(yzm1, Counter(yzm1))
# yzm2 = get_yzm(8)
# print(yzm2, Counter(yzm2))
# print(get_yzm(10))
