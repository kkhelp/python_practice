"""
字典:
    特点:
        键唯一
        有序:没有索引
        可变
    注意:
       1.存储的是键值对
       2.对值没有要求
       3.{} 是字典  空集合 set()
       4. 键必须是不可变类型数据

    创建:
        1.{}
        2.dict()
        3.{}字典推导式

"""

print("-------创建---------")

d1={}
print(type(d1),d1)
d2={"name":"李白","age":18,"gender":"男"}
print(d2)

d3=dict(name='王安石',age=20,gender='男',height=1.768)
print(d3)

d4=dict([('name','bob'),('age',19)]) # 了解
print(d4)

d5={x:x**2 for x in range(5)}

print(d5)

d6={"name":"李白","age":18,"gender":"男","name":"安琪拉"}
print(d6)

d7={(1,2):"李白"}
print(d7)

print("-------容器的通用操作-------------")

d8={"A":"李白","B":18,"C":"男"}

# 判断key 是否存在
print("name" in d8)

print(len(d8))
print(max(d8))
print(min(d8))





