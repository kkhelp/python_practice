"""
@Author: 17932
@Date: 2026/12/1 19:51
@Desc: 浮点型
"""
from decimal import Decimal
# f1 = 1.2e3
# print(f1)
print(0.1 + 0.2) # 0.30000000000000004
print(Decimal(0.1 + 0.2)) # 0.3000000000000000444089209850062616169452667236328125
f1 = Decimal('0.1')
f2 = Decimal('0.2')
print(f1 + f2) # 0.3
isinstance(10, int)