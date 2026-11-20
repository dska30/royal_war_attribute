class troop:          #军队父类，名字，等级，生命值，花费，移速，攻击距离，攻速，伤害，品质，军队类型
    def __init__(self,name,level,hp,cost,speed,attack_distance,attack_speed,damage,grade,kind):
         self.name = name
         self.level = level
         self.hp = hp
         self.cost = cost
         self.speed = speed
         self.attack_distance = attack_distance
         self.attack_speed = attack_speed
         self.damage = damage
         self.grade = grade
         self.kind = kind
    def show(self):
        print(f"<{self.name}>，等级：{self.level}，品质：{self.grade}，生命值：{self.hp}，圣水花费：{self.cost}，移动速度：{self.speed}，攻击距离：{self.attack_distance}，攻速：{self.attack_speed}，伤害：{self.damage}，类型：{self.kind}")
    def die(self):            #当外部修改生命值小于等于0时触发死亡
        if  self.hp <= 0:
            print("似了")



class troop_hero(troop):       #子类英雄卡牌，增加主动技能及主动技能花费属性
    def __init__(self, name, level, hp, cost, speed, attack_distance, attack_speed, damage, grade, kind,skill,skill_cost):
        super().__init__(name, level, hp, cost, speed, attack_distance, attack_speed, damage, grade, kind)
        self.skill = skill
        self.skill_cost = skill_cost
    def show(self):
        super().show()
        print(f"技能： {self.skill} ，技能花费：{self.skill_cost}")


class ghost(troop):              #子类皇家幽灵，增加卡牌特性属性
    def show(self):
        super().show()
        print("卡牌特性：脱离战斗3s后恢复隐身")
    def die(self):
        if  self.hp <= 0:
            print("唔...")

class ghost_Evolution(ghost):         #子子类觉醒幽灵继承幽灵子类，增加觉醒轮次属性
    def __init__(self, name, level, hp, cost, speed, attack_distance, attack_speed, damage, grade, kind,Evolution_cycle):
        super().__init__(name, level, hp, cost, speed, attack_distance, attack_speed, damage, grade, kind)
        self.Evolution_cycle = Evolution_cycle
    def show(self):
      ghost.show(self)
      print(f"觉醒轮次： {self.Evolution_cycle}")
      print("觉醒效果:破隐时空降2个隐身侍从为自己作战")     


 
class queen(troop_hero):            #子子类弓箭女皇继承子类英雄卡牌类，重写打印及死亡函数
     def show(self):
             super().show()
             print("隐身披风：隐身并强化普攻")        
     def die(self):
            if  self.hp <= 0:
                print("我玩个鬼")
    
if __name__ == "__main__":
    ghost_11 = ghost("皇家幽灵", 11, 1210, 3,"快", "中", 1.8, 261, "传奇", "地面近战")    #批量创建不同等级的卡牌
    ghost_11.show()
    ghost_11.hp = 0      #修改hp为0触发死亡
    ghost_11.die()

    queen_11 = queen("弓箭女皇",11,1000,5,"中等","5格",1.2,232,"英雄","地面远程","隐身披风",1)
    queen_11.show()
    queen_11.hp = 0
    queen_11.die()
    queen_11 = queen("弓箭女皇",16,1599,5,"中等","5格",1.2,372,"英雄","地面远程","隐身披风",1)
    queen_11.show()
    queen_11.hp = 0
    queen_11.die()

    ghost_Evolution_11 = ghost_Evolution("觉醒幽灵", 11, 1210, 3,"快", "中", 1.8, 261, "传奇", "地面近战",2)
    ghost_Evolution_11.show()
    ghost_Evolution_11.hp = 0
    ghost_Evolution_11.die()