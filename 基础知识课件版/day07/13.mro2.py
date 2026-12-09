# 定义父类
class Animal:
    """动物类"""
    def __init__(self, name, **kwargs):
        print("Animal父类构造方法")
        self.name=name
        super().__init__(**kwargs)

# 定义父类
class Fish(Animal):
    """鱼类类"""
    def __init__(self, name=None, **kwargs):
        print("Fish父类构造方法")
        super().__init__(name,**kwargs)  # 传递剩余参数

# 定义父类
class Person(Animal):
    """人类类"""
    def __init__(self, name=None, gender=None, **kwargs):
        print("Person父类构造方法")
        self.gender = gender
        super().__init__(name,**kwargs)  # 传递剩余参数

# 定义子类
class RoboticFish(Fish, Person):
    """鱼形机器人类"""
    def __init__(self, name, gender, power_capacity):
        print("RoboticFish子类构造方法")
        self.power_capacity = power_capacity
        super().__init__(name=name,  gender=gender)

    def __str__(self):
        return f"鱼形机器人名字：{self.name}，性别：{self.gender}，电量：{self.power_capacity}"

# 测试
# 查看方法解析顺序MRO
# print(RoboticFish.__mro__)
r = RoboticFish("落雁", "女",98)
print(r)