class Unit:
    def __init__(self, health=100, mana=100, level=1):
        self.health = health
        self.mana = mana
        self.level = level

class Character(Unit):
    equipment = []
    def __init__(self, name):
        super().__init__()
        self.name = name

class Monster(Unit):
    def __init__(self, exp_grade):
        super().__init__()
        self.exp_grade = exp_grade

class Wolf(Monster):
    def __init__(self):
        super().__init__(exp_grade=5)

class PlayerClass():
    ADD, SUBTRACT, MULTIPLY, DIVIDE, NONE = range(5)