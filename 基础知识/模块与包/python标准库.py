"""
@Author: 匿名用户
@Date: 2026/12/12 11:41
@Desc: python标准库
"""
from datetime import datetime

"""
datetime模块
官方文档地址：https://docs.python.org/zh-cn/3.13/library/datetime.html#
"""
# now_time = datetime.now()
# print(now_time, "当前时间")
# print(now_time.year, "当前年份")
# print(now_time.month, "当前月份")
# print(now_time.day, "当前日期")
# print(now_time.hour, "当前小时")
# print(now_time.minute, "当前分钟")
# print(now_time.second, "当前秒数")
# print(now_time.timestamp(), "当前时间戳")
# print(now_time.weekday(), "当前星期数") # 星期一~天 0-6
# # 当前时间格式化
# print(now_time.strftime('%A'))

"""
random 模块

"""
import random
seed_int = random.randint(1, 100)
print(seed_int, "种子值")
# 种子值相同，则随机结果相同
# random.seed(a=seed_int)
for i in range(10):
    print(random.randint(1, 10))