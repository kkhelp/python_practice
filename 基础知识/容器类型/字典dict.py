"""
@Author: 匿名用户
@Date: 2026/12/5 16:38
@Desc: 字典dict
"""

# book_id, book_name, book_author, book_price = "1", "2", "3", "4"
# 变量名相同也不能省略简写
# dict1 = dict(book_id, book_name, book_author, book_price)
# print(dict1)




"""
字典练习
"""
# str1 = "asgsgmdogioagoeioan"
# dict_str = {}
# for n in str1:
#     if n in dict_str:
#         dict_str[n] += 1
#     else:
#         dict_str[n] = 1
# print(dict_str, " dict_str")

dict1 = { "name": "张三", "age": 18 }
# dict1.update(city="北京", height=1.75) # 添加新的键值对（元素）
# dict1.update({"city": "北京", "height": 1.75}) # 添加新的键值对（元素）
# dict1.update(("city", "北京")) # 抛异常
# dict1.update({ "age": 20 }) # 更新已有键的值
# print(dict1.get("price")) # 没有的键，返回None

# key存在返回对应value，
# key不存在返回默认值，并添加键值对
# print(dict1.setdefault("city", "北京"))

print(dict1)


