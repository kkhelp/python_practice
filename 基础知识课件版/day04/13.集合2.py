"""
集合:
    特点:
        无序: 非添加顺序
        可变:原地修改
        唯一: 元素不能重复
    创建:
        {}
        set()
        {}集合推导式
"""
s1={11,22,33}
print(s1,id(s1))
print("添加------")
s1.add(44)
print(s1,id(s1))

print("删除------")
# 没有对应元素会报错
s1.remove(44)
print(s1,id(s1))
# 没有对应元素不会报错
s1.discard(111)
print(s1,id(s1))


s1.clear()
print(s1,id(s1))
print("修改------")

s2={33,44,55,66}
print(s2,id(s2))

s2.update({11,22,33})
print(s2,id(s2))

print("查询------")
print(66 in s2)



print("集合操作-------------------函数实现 ")


s3={1,2,3,4}
s4={3,4,5,6}

print("交集",s3.intersection(s4))
# 原地修改
# s3.intersection_update(s4)

print("并集",s3.union(s4))

print("差集",s3.difference(s4))
print("差集",s4.difference(s3))
print("对称差集",s3.symmetric_difference(s4))


print("----符号")
print("交集",s3 & s4)
print("并集",s3 | s4)
print("差",s3 - s4)
print("差",s4 - s3)
print("对称差集",s4 ^ s3)











