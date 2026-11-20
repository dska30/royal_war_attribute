class shell:            #法术父类，名字，等级，花费，攻击半径，伤害，对塔伤害，品质，法术类型
    def __init__(self, name,level,cost,set_speed, attack_radius,damage,damage2towel,      grade, kind):
         self.name = name
         self.level = level
         self.cost = cost
         self.set_speed = set_speed
         self.attack_radius= attack_radius
         self.damage = damage
         self.grade = grade
         self.damage2towel = damage2towel
         self.kind = kind
    def get_text(self):
        return (f"<{self.name}>，等级：{self.level}，品质：{self.grade}，圣水花费：{self.cost}，部署时间：{self.set_speed}s，生效半径：{self.attack_radius}格，伤害：{self.damage}，类型:{self.kind}")
    def show(self):
        print(self.get_text())

class poison(shell):     #子类毒药法术，增加持续时间与减速属性
    def __init__(self, name, level, cost, set_speed, attack_radius, damage, damage2towel, grade, kind,last_time,slow):
        super().__init__(name, level, cost, set_speed, attack_radius, damage, damage2towel, grade, kind)
        self.last_time = last_time
        self.slow = slow
    def get_text(self):
        text = super().get_text().replace("伤害","每秒伤害")+(f"，持续时长：{self.last_time}s，减速：{self.slow}%")
        return text
    def show(self):
        print(self.get_text())

class zap(shell):        #子类小电法术，增加眩晕时长属性
    def __init__(self, level,damage,damage2towel,name="小电",  cost=2, set_speed=1, attack_radius=2.5,   grade="普通", kind="小型法术",stun_duration=0.5):
        super().__init__(name, level, cost, set_speed, attack_radius, damage, damage2towel, grade, kind)
        self.stun_duration = stun_duration
    def get_text(self):
        text = super().get_text() + (f"，眩晕时长：{self.stun_duration}")
        return text
    def show(self):
         print(self.get_text())

class zap_Evolution(zap):      #子子类觉醒小电，增加觉醒轮次属性
    def __init__(self, level,damage,damage2towel,Evolution_cycle=2,name="觉醒小电",  cost=2, set_speed=1, attack_radius="2.5-3",   grade="普通", kind="小型法术",stun_duration=0.5):
        super().__init__(name, level, cost, set_speed, attack_radius, damage, damage2towel, grade, kind)
        self.stun_duration = stun_duration
        self.Evolution_cycle = Evolution_cycle
    def show(self):
         print(self.get_text())
         print(f"，觉醒轮次：{self.Evolution_cycle}")
         print(f"觉醒效果：释放2次小电！")






if __name__ == "__main__":
    fireball_11 = shell("火球",11,4,1,2.5,688,159,"稀有","中型法术")  #批量创建不同等级的卡牌
    fireball_11.show()

    poison_11 = poison("毒药",11,4,1,3.5,92,21,"史诗","中型法术",8,15)
    poison_11.show()

    zap_11 = zap(11,192,48)
    zap_11.show()

    zap_Evolution_11 = zap_Evolution(11,192,48)
    zap_Evolution_11.show()