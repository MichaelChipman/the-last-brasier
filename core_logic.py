import random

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

    def is_ended(self):
        return self.is_game_over() or self.is_victory()

    def is_game_over(self):
        return self.light <=0

    def is_victory(self):
        return self.day > self.max_days and self.light > 0

    def forage_timber(self):
        if self.is_ended():
            return "Game has ended."
        if self.actions_left > 0:
            self.timber += 2
            self.actions_left -= 1
            return "Timber foraged! Current timber: {}".format(self.timber)
        return "No actions left"

    def harvest_aether(self):
        if self.is_ended():
            return "Game has ended."
        if self.actions_left > 0:
            self.aether += 1
            self.actions_left -= 1
            return "Aether harvested! Current aether: {}".format(self.aether)
        return "No actions left"

    def stoke_brazier(self):
        if self.is_ended():
            return "Game has ended."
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
        if self.is_ended():
            return "Game has ended."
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
        if self.is_ended():
            return "Game has ended."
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

    def resolve_night(self):
        if self.is_ended():
            return "Game has ended."
        base_drain = 10 + (self.day * 10)
        protection = (self.brazier_level - 1) * 5
        events = ["Calm Night", "Clear Sky", "Howling Gale", "Shadow Beast"]
        weights = [40, 20, 25, 15]
        event = random.choices(events, weights=weights, k=1)[0]

        if event == "Calm Night":
            event_modifier = 0
        elif event == "Clear Sky":
            event_modifier = -5
        elif event == "Howling Gale":
            event_modifier = 10
        elif event == "Shadow Beast":
            event_modifier = 5 if self.brazier_level >= 2 else 15

        total_drain = max(5, base_drain - protection + event_modifier)
        self.light = max(0,  self.light - total_drain)

        if self.is_game_over():
            return f"{event} occurred! Light drained by {total_drain}. The brazier has gone out! Game Over!"
        self.day += 1
        self.actions_left = 3

        if self.is_victory():
            return f"{event} occurred! Light drained by {total_drain}. You survived the final night with {self.light} light remaining!"
        elif self.wisps > 0:
            self.timber += self.wisps
            self.aether += self.wisps
            return f"{event} occurred! Light drained by {total_drain}. Current light: {self.light}. Wisps collected {self.wisps} timber and aether. Day {self.day} begins."
        else:
            return f"{event} occurred! Light drained by {total_drain}. Current light: {self.light}. Day {self.day} begins."