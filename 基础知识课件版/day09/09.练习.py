"""
题目要求：
1.编写一个函数，生成指定长度的随机验证码，要求：
    1. 验证码包含大写字母、小写字母和数字；
    2. 长度由用户输入指定（范围：4-8 位）；
    3. 确保每个验证码中至少包含 1 个大写字母、1 个小写字母和 1 个数字；
    4. 返回生成的验证码。
    5. 如果长度不符合要求 抛出一个自定义异常 CountError 对异常进行捕获

2.拿到结果后 获取每一个字符出现的次数 Counter()
"""
import random
import string
from collections import Counter


class CountError(Exception):
    pass

def gen_code(count):# 6 7
    '''
    1.对 count 进行判断 如果不满足 4-8  抛出 CountError
    2.准备数据 大写字母 小写字母 数字
    3.从大写字母 小写字母 数字 中随机获取一个 用列表存储结果
    4.后面的几位生成 从大写字母 小写字母 数字拼接完成的字符串内 随机获取 count-3个
    5.将3和4的结果 放到一起
    6.打乱顺序
    7.将列表转为字符串进行返回
    '''
    # 1.对 count 进行判断 如果不满足 4-8  抛出 CountError
    if count<4 or count>8:
        raise CountError("数量不满足要求")
    #2.准备数据 大写字母 小写字母 数字
    l=string.ascii_lowercase
    u=string.ascii_uppercase
    d=string.digits
    # 3.从大写字母 小写字母 数字 中随机获取一个 用列表存储结果
    code=[random.choice(l),random.choice(u),random.choice(d)]
    #4.后面的几位生成 从大写字母 小写字母 数字拼接完成的字符串内 随机获取 count-3个 将3和4的结果 放到一起
    code+=random.choices(l+u+d,k=count-3)
    #5.打乱顺序
    random.shuffle(code)
    #6.将列表转为字符串进行返回
    return ''.join(code)

#调用函数获取结果
code = gen_code(7)



print(code)
# print("".join(["A","B","C","D","E","F"]))

c = Counter(code)

for e in c:
    print(e,c[e])
