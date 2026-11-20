class building:                               #建筑父类，生命值，等级，建筑持续时长，伤害，名字，花费，部署时间，品质，建筑类型
    def __init__(self,hp, level,last_time,damage,name,  cost, set_speed,   grade, kind):
         self.name = name
         self.level = level
         self.cost = cost
         self.set_speed = set_speed
         self.damage = damage
         self.grade = grade
         self.kind = kind
         self.last_time = last_time
         self.hp = hp
    def get_text(self):                    #拿到字符串方便修改打印
        return (f"<{self.name}>，等级：{self.level}，品质：{self.grade}，生命值：{self.hp}，圣水花费：{self.cost}，持续时间：{self.last_time}，部署时间：{self.set_speed}s，伤害：{self.damage}，类型:{self.kind}")
    def show(self):
        print(self.get_text())

class Cannon(building):                      #创建子类加农炮，增加攻击半径属性
    def __init__(self,hp, level, damage,last_time=30, name="加农炮", cost=3, set_speed=1, grade="普通", kind="防御型建筑",attack_radius=5.5):
        super().__init__(hp,level, damage, last_time,name, cost, set_speed, grade, kind)
        self.attack_radius = attack_radius
    def get_text(self):                     #重写打印文本
        text = super().get_text() + (f"，攻击距离：{self.attack_radius}格")
        return text
    def show(self):
        print(self.get_text())

class Cannon_Evolution(Cannon):              #创建子子类觉醒加农炮，增加觉醒轮次属性
    def __init__(self,hp, level, damage,last_time=30, name="觉醒加农炮", cost=3, set_speed=1, grade="普通", kind="防御型建筑",Evolution_cycle=2):
        super().__init__(hp,level, damage, last_time,name, cost, set_speed, grade, kind)
        self.Evolution_cycle = Evolution_cycle
    def show(self):                               #重写show函数
        super().show()
        print(f"觉醒轮次：{self.Evolution_cycle}")
        print("觉醒效果：在距离自身的前后2排发射炮弹！")


if __name__ == "__main__":
    Cannon_11 = Cannon(824,11,202)    #批量创建不同等级的卡牌
    Cannon_11.show()

    Cannon_Evolution_11 = Cannon_Evolution(824,11,202)
    Cannon_Evolution_11.show()