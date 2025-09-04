'''
activity to practice pokemon OOP
'''

class Pokemon():

    def  __init__(self, name, type, weak_to_type, attack_name, level):
        self.name = name
        self.type = type
        self.weak_to_type = weak_to_type
        self.attack_name = attack_name
        self.level = level
        
    def attack(self):
        print(f"{self.name}used {self.attack_name}.it was a hit!")

    def levelup(self,  number):
        new_level = self.level + number
        print(f"{self.name}has leveled up to {self.level}!")

Pokemon1 = Pokemon("froakie", "water", "grass", "water blast",5)
Pokemon1.attack()
Pokemon1.levelup(1)