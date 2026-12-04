"""
@Author: 匿名用户
@Date: 2026/12/2 20:53
@Desc: 
"""
names = ["Alice", "Bob", "Charlie", "David", "Emma", "Frank"]
# 判断指定元素是否为容器的成员
print("Emma" in names) # True
print("Ema" in names) # False

# 获取容器的长度
print(len(names)) # 6

# 遍历容器
for name in names:
    print(name, end=",")
print()
# 获取容器中的最大值与最小值，要求元素都是可比较的
print(max(names)) # Frank
print(min(names)) # Alice
# lt1使用min()max()就会抛出TypeError异常
# lt1 = [10, 20, 6.6, "张三", "Charlie", True]
# print(min(lt1)) # TypeError
# print(max(lt1)) # TypeError

# 容器元素累加
# print(sum(names)) # TypeError: unsupported operand type(s) for +: 'int' and 'str'
lt2 = [1, 2, 3]
print(sum(lt2)) # 6