"""
@Author: 匿名用户
@Date: 2026/12/15 19:37
@Desc: re模块
官方文档地址：https://docs.python.org/zh-cn/3.13/library/re.html#re.search
re.search(pattern, string, flags)
匹配字符串中第一次出现的匹配项，返回匹配对象，匹配失败返回None


"""
import re

s1 = "H248el4l55ohel4loW1or1ld"
# 扫描字符串，根据正则表达式，匹配第一个匹配项
# res = re.search(r"\d", s1)
# res = re.search(r"\d+", s1)
# print(res.start(), s1[res.start()]) # 匹配项的起始索引
# print(res.end(), s1[res.end() - 1]) # 匹配项的结束索引
# print(res.group()) # 匹配到的内容

# 匹配整个字符串是否符合正则表达式，是完整的匹配
# search 是匹配子串
# res = re.fullmatch(r"\d+", s1)

s2 = "13456568989"
s2 = "afasg@163.com"
# 匹配字符串开头零个或多个符合正则表达式的字符
# res = re.match(r"[A-Za-z0-9]+(@)(163|126|qq|gmail)(\.com)", s2)

# 用正则表达式分割字符串
# res = re.split(r"[@.]", s2) # ['afasg', '163', 'com']
# 如果正则里存在括号，则括号里的内容也将包含在返回的列表中
# res = re.split(r"(@|\.)", s2) # ['afasg', '@', '163', '.', 'com']

# res = re.findall(r"\d+", s1)

# res = re.sub(r"[A-Z]", "|", s1)

# print(f"res: {res}")