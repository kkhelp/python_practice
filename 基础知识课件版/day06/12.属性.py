"""
 属性: name age height
        实例属性: 每一个对象独有的
        类属性: 所有对象共享的

       self:对象本身
对象的创建流程:
    __init__:`方法的主要作用是在创建类的对象时，对对象的属性进行初始化(赋值就是初始化)
    __new__:此方法进行对象的创建
对比:
    代码位置不同:
        类属性: 类中方法外
        实例属性: __init__方法内声明
    调用方式不同:
        类属性: 推荐使用 类名.属性名
        实例属性: 对象名.属性名
    在内存中开辟空间数量不同:
        类属性: 开辟一块空间被所有对象共享
        实例属性: 每创建一次对象 就会开辟一块独立空间

"""

class Dog:
    #类属性
    address="中华田园"

    # def __new__(cls, *args, **kwargs):
    #     #instance 实例|对象
    #     instance = super().__new__(cls)
    #     print("__new__ id",id(instance),hex(id(instance)))
    #     return instance

    def __init__(self,name,color):
        # print("__init__ id",id(self),hex(id(self)))
        #实例属性
        self.name=name
        self.color=color


# 创建d1对象
d1=Dog("旺财","黄色")
print("d1",d1.__dict__,d1.address,Dog.address)

d2=Dog("大黑","黑色")
print("d2",d2.__dict__,d2.address,Dog.address)
#给d2对象新增了一个实例属性 address="深圳宝安"
d2.address="深圳宝安"
# Dog.address="深圳西乡"
print("d2",d2.__dict__,d2.address,Dog.address)

d3=Dog("小白","白色")
print("d3",d3.__dict__,Dog.address)
