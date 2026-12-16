"""
random: 产生随机值
random: 随机获取值
"""
import math
import random

for i in range(100):
    # num = random.random() # [0, 1) 随机小数
    # num=random.randint(1,20)  #[a,b] 指定范围的随机整数
    # num = random.uniform(1, 10) # [a,b]|[a,b) 指定范围的随机小数
    # num=random.randrange(1,10,2)# 1 3 5 7 9
    # num=random.randrange(0,101,2)# [0,100]内随机的偶数值
    num=random.randrange(100,0,-2)# [0,100]内随机的偶数值
    # print(num, i + 1)


print("---------------------")
'''
|                  函数名                  |                        说明                        |                             示例                             |
| :--------------------------------------: | :------------------------------------------------: | :----------------------------------------------------------: |
|           `random.choice(seq)`           | 从非空序列（列表 / 字符串 / 元组）中随机选一个元素 |            `random.choice(['a', 'b', 'c'])` → 'b'            |
| `random.choices(seq, weights=None, k=n)` |  从序列中**有放回**随机选 n 个元素（可指定权重）   | `random.choices([1,2,3], weights=[0.1,0.1,0.8], k=2)` → [3,3] |
|        `random.sample(seq, k=n)`         | 从序列中**无放回**随机选 n 个元素（n ≤ 序列长度）  |           `random.sample([1,2,3,4], k=2)` → [3,1]            |
|          `random.shuffle(seq)`           | 原地打乱可变序列（如列表，不可用于字符串 / 元组）  |   `lst = [1,2,3]; random.shuffle(lst)` → lst 变为 [2,1,3]    |
'''

l1=['吴亦凡','李易峰','罗志祥','坤坤']
# 随机获取一个值
r1 = random.choice(l1)
print("r1",r1)

r2=random.choices(l1,k=2)
# weights 指定权重 权重越高 出现的概率越大
# r2=random.choices(l1,weights=[0.7,0.1,0.1,0.1],k=2)
print("r2",r2)

# 无返回的获取
r3=random.sample(l1,k=2)
print("r3",r3)

print("l1",l1)
# 打乱顺序
random.shuffle(l1)


print("l1",l1)


