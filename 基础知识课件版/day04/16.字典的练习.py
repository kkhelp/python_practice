"""
@Author:志哥
@Date:2026/12/5 17:07
@Desc:
"""


str1="AAABBBB" # 字典实现

d1={}
for e in str1:
    d1[e]=d1.get(e,0)+1


print(d1)