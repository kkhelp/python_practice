"""
@Author: 匿名用户
@Date: 2026/12/9 16:28
@Desc: 愤怒的小鸟案例练习
在这个模拟的愤怒的小鸟游戏世界里，绿色的小猪偷走了小鸟们的蛋，
这引发了小鸟们的愤怒，它们决定展开反击。
每只小鸟都具有独特的颜色，并且各自拥有不同的技能，
玩家需要操控这些小鸟，利用它们的技能去攻击小猪们建造的各种障碍物，
从而达成击败小猪、夺回鸟蛋的目标。
"""

# 小鸟🐦类，定义小鸟的属性和方法
class Birds:
    def __init__(self, name, color, skill_description):
        self.name = name # 小鸟的名字
        self.color = color # 小鸟的颜色，区分不同小鸟
        self.skill_description = skill_description # 小鸟的技能描述

    def fly(self):
        print(f"会飞.")
    def call(self):
        print(f"会鸣叫.")

# 障碍物类，定义障碍物的属性和方法
class Obstacle:
    def __init__(self, name, strength):
        self.name = name # 障碍物的名字
        self.strength = strength # 障碍物的强度，能承受的伤害
    def be_attacked(self, bird):
        if self.strength <= 0:
            print(f"{self.name} 障碍物已经倒下了，无法被攻击")
            return
        # 被小鸟攻击的过程
        print(f"{bird.name} 攻击了 {self.name} 障碍物")
        # 更新障碍物的强度
        if isinstance(bird, RedBirds):
            self.strength -= 10
        elif isinstance(bird, BlueBirds):
            self.strength -= 5
        elif isinstance(bird, YellowBirds):
            self.strength -= 8
        else:
            raise TypeError("bird参数类型错误，要求Birds的子类")
        # 输出攻击和受损信息
        if self.strength <= 0:
            print(f"{self.name} 障碍物被击败了")
        else:
            print(f"{self.name} 障碍物被攻击，剩余强度为 {self.strength}")


# 小鸟一号
class RedBirds(Birds):
    def __init__(self, name = '小红', color = '红色', skill_description = '喷火'):
        super().__init__(name, color, skill_description)
    def fly(self):
        print(f"{self.color}{self.name} 稳定速度飞行.")
    def call(self):
        print(f"{self.color}{self.name} 咕咕叫.")
# 小鸟二号
class BlueBirds(Birds):
    def __init__(self, name = '小蓝', color = '蓝色', skill_description = '冰冻'):
        super().__init__(name, color, skill_description)
    def fly(self):
        print(f"{self.color}{self.name} 快速飞行.")
    def call(self):
        print(f"{self.color}{self.name} 吱吱叫.")
# 小鸟三号
class YellowBirds(Birds):
    def __init__(self, name = '小黄', color = '黄色', skill_description = '放电'):
        super().__init__(name, color, skill_description)
    def fly(self):
        print(f"{self.color}{self.name} 优雅飞行.")
    def call(self):
        print(f"{self.color}{self.name} 嗡嗡叫.")

red = RedBirds()
blue = BlueBirds()
yellow = YellowBirds()
obstacle1 = Obstacle("小猪的家", 100)

while obstacle1.strength > 0:
    obstacle1.be_attacked(red)
    obstacle1.be_attacked(blue)
    obstacle1.be_attacked(yellow)

