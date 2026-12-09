"""
Birds
"""


# 基类

class Birds:
    def __init__(self, name, color, skill_description):
        self.name = name
        self.color = color
        self.skill_description = skill_description

    def fly(self):
        print("小鸟飞....")

    def call(self):
        print("小鸟叫")

    def use_skill(self):
        print(f"{self.name} 使用了 {self.skill_description}")

class YellowBirds(Birds):
    # def __init__(self, name, color, skill_description):
    #     super().__init__(name, color, skill_description)

    def fly(self):
        print(f"{self.name} 快速飞行")

    def call(self):
        print(f"{self.name} 渣渣叫....")

class RedBirds(Birds):
    def __init__(self):
        super().__init__("红鸟", "红色", "喷火")

    def fly(self):
        print(f"{self.name} 稳定速度飞行")

    def call(self):
        print(f"{self.name} 吱吱叫.....")


class BlueBirds(Birds):
    def __init__(self):
        super().__init__("蓝鸟", "蓝色", "冰冻")

    def fly(self):
        print(f"{self.name} 优雅飞行")

    def call(self):
        print(f"{self.name} 嘎嘎 叫.....")



class Obstacle:
    def __init__(self,name,strength):
        self.name = name
        self.strength = strength

    def be_attacked(self,bird):
        """
        模拟障碍物被小鸟攻击的过程，根据小鸟的类型计算伤害，并更新障碍物的强度，同时输出攻击和受损信息，让玩家了解游戏进展。
        1.展示攻击小鸟的信息
        2.根据小鸟的类型 计算不同的伤害值
            红鸟 15
            蓝鸟 20
            黄鸟 25
        3.根据障碍物被攻击后的强度输出信息
          强度<=0 障碍物被摧毁
          强度 > 0 障碍物被攻击了 强度还有多少
        """
        #todo 如果障碍物的强度已经<=0 则被摧毁了 不再继续攻击
        if self.strength<=0:
            return


        # 1.展示攻击小鸟的信息
        print(f"{bird.name} 向{self.name}发起了攻击")
        bird.fly()
        bird.call()
        bird.use_skill()
        #2.根据小鸟的类型 计算不同的伤害值 isinstance(对象,类型)
        if isinstance(bird,RedBirds):
            self.strength-=15
        elif isinstance(bird,BlueBirds):
            self.strength-=20
        elif isinstance(bird,YellowBirds):
            self.strength-=25

        #3.根据障碍物被攻击后的强度输出信息
        if self.strength<=0:
            print(f"{self.name}被摧毁了")
        else:
            print(f"{self.name} 被攻击了 强度还有{self.strength}")









r1=RedBirds()
b1=BlueBirds()
y1=YellowBirds("黄鸟","黄色","分身")

o1=Obstacle("塔楼",200)

# o1.be_attacked(r1)
# o1.be_attacked(b1)
# o1.be_attacked(y1)
while o1.strength>=0:
    o1.be_attacked(r1)

    o1.be_attacked(b1)
    o1.be_attacked(y1)