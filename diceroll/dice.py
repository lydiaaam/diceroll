import random
from .exceptions import DiceRollError

class Dice:
    def __init__(self, sides, modifier=0):
        if sides < 1:
            raise DiceRollError('Dice must have at least one side.')
        self.sides = sides
        self.modifier = modifier

    def roll(self):
        result = random.randint(1, self.sides)
        return result + self.modifier

    def set_modifier(self, modifier):
        self.modifier = modifier

    def __repr__(self):
        if self.modifier:
            return f"d{self.sides}+{self.modifier}"
        return f"d{self.sides}"