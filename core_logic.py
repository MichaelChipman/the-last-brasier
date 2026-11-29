class Game:
    def __init__(self):
        self.day = 1
        self.max_days = 5
        self.light = 50
        self.max_light = 100
        self.timber = 2
        self.aether = 1
        self.brazier_level = 1
        self.wisps = 0
        self.max_wisps = 3
        self.actions_left = 3

    def is_game_over(self):
        return True if self.light <=0 else False

    def is_victory(self):
        return True if self.day > self.max_days and self.light > 0 else False

    def forage_timber(self):
        if self.actions_left > 0:
            self.timber += 2
            self.actions_left -= 1
            return "Timber foraged! Current timber: {}".format(self.timber)
        return "No actions left"

    def harvest_aether(self):
        if self.actions_left > 0:
            self.aether += 1
            self.actions_left -= 1
            return "Aether harvested! Current aether: {}".format(self.aether)
        return "No actions left"

    def stoke_brazier(self):
        if self.actions_left <= 0:
            return "No actions left"
        if self.timber < 2:
            return "Not enough timber to stoke the brazier"
        self.timber -= 2
        self.light += 25 + (self.brazier_level - 1) * 5
        if self.light > self.max_light:
            self.light = self.max_light
        self.actions_left -= 1
        return "Brazier stoked! Current light: {}".format(self.light)

    def upgrade_brazier(self):
        if self.actions_left <= 0:
            return "No actions left"
        if self.aether < 2:
            return "Not enough aether to upgrade the brazier"
        if self.timber < 2:
            return "Not enough timber to upgrade the brazier"
        
        self.aether -= 2
        self.timber -= 2
        self.brazier_level += 1
        self.actions_left -= 1
        return "Brazier upgraded! Current level: {}".format(self.brazier_level)

    def summon_wisp(self):
        if self.actions_left <= 0:
            return "No actions left"
        if self.aether < 2:
            return "Not enough aether to summon a wisp"
        if self.wisps == self.max_wisps:
            return "Maximum wisps reached"
        
        self.aether -= 2
        self.wisps += 1
        self.actions_left -= 1
        return "Wisp summoned! Current wisps: {}".format(self.wisps)