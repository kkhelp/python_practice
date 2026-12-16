"""
datettime
"""

from datetime import datetime

d1=datetime.now()

print(d1)# 2026-12-12 11:45:02.162720

d2=datetime.today()
print(d2)

d3=datetime(2000,3,6,8,9,10)
print(d3)

print("year",d2.year)
print("month",d2.month)
print("day",d2.day)

print(d2.weekday())# 5 # 周一是 0

print("--------")
d4=datetime.now()
#todo 日期对象转为字符串
# r1 = d4.strftime("%Y-%m-%d %H:%M:%S") #2026-12-12 11:50:12
r1 = d4.strftime("%Y年%m月%d日 %H时%M分%S秒") # 2026年12月12日 11时50分46秒
print(r1,type(r1))

#todo 字符串转为日期对象

s1="2026-12-12 11:50:12"
d5=datetime.strptime(s1,"%Y-%m-%d %H:%M:%S")
print(d5,type(d5))

print("--------")


today = datetime.today()

birthday=datetime(2000,3,4,5,6,7)
# 日期差值
print(today-birthday)


print(today.date()) # 年月日
print(today.time())#时分秒


import time
print(time.time())
# 纳秒
print(time.time_ns())

# 睡5s
time.sleep(5)
print(time.time())

print("GameOver")


















