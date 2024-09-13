import random
from .exceptions import DiceRollError

class Die:
    def __init__(self, sides, explode=False, explode_value=None):
        self.sides = sides
        self.explode = explode
        self.explode_value = explode_value if explode_value is not None else sides
        if self.sides < 1:
            raise DiceRollError("Die must have at least 1 side.")

    def roll_once(self):
        return random.randint(1, self.sides)

    def roll(self):
        results = []
        value = self.roll_once()
        results.append(value)
        # Exploding dice, reroll and add if rolled value matches explode_value
        while self.explode and value == self.explode_value:
            value = self.roll_once()
            results.append(value)
        return results
