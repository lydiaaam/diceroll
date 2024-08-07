import random
from diceroll.utils import parse_dice_notation

class Dice:
    def __init__(self, sides, custom_faces=None, reroll=None):
        self.sides = sides
        self.custom_faces = custom_faces or list(range(1, sides + 1))
        self.reroll = reroll

    def roll(self):
        value = random.choice(self.custom_faces)
        # If reroll is enabled, reroll if value is in reroll
        if self.reroll and value in self.reroll:
            attempts = 0
            while value in self.reroll and attempts < 100:
                value = random.choice(self.custom_faces)
                attempts += 1
        return value

    @staticmethod
    def from_string(notation):
        sides, custom_faces, reroll = parse_dice_notation(notation)
        return Dice(sides, custom_faces, reroll)
