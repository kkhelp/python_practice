"""
英雄类:
虞姬  吕布
 属性:名字 血量
 方法: 打击(枪对象,接收另一英雄对象)
            枪对象.shoot(接收另一英雄对象)

枪类:
    name
    伤害值
    方法:
    shoot(人对象):
        人对象血量-伤害值

class Hero:

class Gun:
"""


class Hero:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    def fire(self, gun, hero):
        """
        当前英雄使用 武器 攻击另一英雄
        :param gun: 武器
        :param hero: 另一个英雄
        :return:
        """
        print(f"{self.name}使用{gun.name}攻击{hero.name}")
        gun.shoot(hero)


class Gun:
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage

    def shoot(self,hero):
        """
        使用枪 攻击英雄
        :param hero: 被攻击的英雄
        :return:
        """
        hero.hp-=self.damage
        if hero.hp<=0:
            print(f"{hero.name}被打死了 ")
        else:
            print(f"{hero.name}被打伤了 血量还有{hero.hp}")

h1=Hero("虞姬",100)
h2=Hero("吕布",100)
g1=Gun("狙击枪",3)


while h2.hp>=0:
    h1.fire(g1,h2)


# h1.fire(g1,h2)
# h1.fire(g1,h2)
# h1.fire(g1,h2)
# h1.fire(g1,h2)
# h1.fire(g1,h2)
# h1.fire(g1,h2)
# h1.fire(g1,h2)
# h1.fire(g1,h2)