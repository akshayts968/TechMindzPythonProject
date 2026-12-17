class Potions:
    def __init__(self):
        self.hsmall = 0
        self.hmedium = 0
        self.hlarge = 0
        self.hgiant = 0
        self.hultimate = 1000
        self.msmall = 0
        self.mmedium = 0
        self.mlarge = 0
        self.mgiant = 0
        self.multimate = 1000


class Health(Potions):
    def __init__(self):
        super().__init__()
        self.hsmall = 50
        self.hmedium = 100
        self.hlarge = 250
        self.hgiant = 500
        self.hultimate = 1000



class Mana(Potions):
    def __init__(self):
            super().__init__()
            self.msmall = 30
            self.mmedium = 75
            self.mlarge = 150
            self.mgiant = 300
            self.multimate = 1000



class Mixed(Potions):
    pass


class Buff(Potions):
    pass