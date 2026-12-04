"""
@Author: 17932
@Date: 2026/12/2 14:17
@Desc: 字典
"""

"""
字典dict就是键值对(key-value)的集合
key必须是不可变的对象
字典查询修改很快，占用内存空间大
"""
d = { "name": "张三", "age": 12, "height": 1.82 }
print(d.get("age")) # 存在key返回value，没有返回None
print("p" in d) # key存在返回True，否则返回False

""""
set key值集合，相比dict没有value
"""
s = "dasgds"
print(list(s))