"""
@Author:志哥
@Date:2026/12/5 16:54
@Desc:
"""

d1={"name":"张三","age":20}
print(d1,id(d1))
print("----新增")
d1['height']=1.78
print(d1,id(d1))

d1.setdefault("gender","男")
d1.setdefault("name","王安石")
print(d1)
print("----删除")

# del d1['age']
# d1.pop('name')
d1.popitem() # 删除最后的键值对
print(d1)
print("----修改")

d2={"name":"张三","age":20}
print(d2)
# d2['name']='王安石'
d2.update({
    'name':"安琪拉",
    'gender':'女'
})
print(d2)

print("----查询----")

print(d2) # {'name': '安琪拉', 'age': 20, 'gender': '女'}

# print(d2['name2']) # key 不存在会报错
print(d2.get('name'))
print(d2.get('name2')) # None
print(d2.get('name2',"妲己")) # None


# 获取所有的key
keys = d2.keys()
print(keys)

# 获取所有的value
vs = d2.values()
print(vs)

print("---- 遍历  获取key ----")
d3={"name":"李白","age":18,"gender":"男"}

for key in d3.keys():
    print(key,d3[key])
print("---- 直接遍历 ----")

for k in d3:
    print(k,d3.get(k))

print("---- 获取键值 ----")

for k,v in d3.items():
    print(k,v)


print("-----------------------其他 了解")

d3={"name":"李白","age":18,"gender":"男"}
print(d3,id(d3))
d4 = d3.copy()
print(d4,id(d4))

print(dict.fromkeys([1, 2, 3],"A"))