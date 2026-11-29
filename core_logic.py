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