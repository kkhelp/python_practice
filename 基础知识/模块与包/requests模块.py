"""
@Author: 匿名用户
@Date: 2026/12/15 20:51
@Desc: requests模块
"""
import requests

res = requests.get("https://www.baidu.com/")

# print(res.text)
print(res.content)
print(res.status_code)
print(res.headers)
