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
print("-------------创建-------------------")

s1={11,22,33,44,55,66,66}
print(s1,type(s1))

s2=set([1,2,3,4])
print(s2,type(s2))

s3=set("Hello")
print(s3,type(s3))
s4=set((1,2,3,4))
print(s4,type(s4))
s5=set(range(10))
print(s5,type(s5))



s6={i**2 for i in range(9)}
print(s6,type(s6))

print("-------------容器的通用操作-------------------")


s7={"刘备","关羽","张飞","诸葛亮"}

print("刘备" in s7)
print(len(s7))

s8={11,22,33,44,55}
print(s8)
print(max(s8))
print(min(s8))
print(sum(s8))


for e in s8:
    print(e)













