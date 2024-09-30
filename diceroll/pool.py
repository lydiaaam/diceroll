from .dice import Dice
from .exceptions import DiceRollException
import random

class DicePool:
    def __init__(self, num_dice, sides, reroll=None):
        self.num_dice = num_dice
        self.sides = sides
        self.reroll = reroll

    def roll(self):
        results = []
        for _ in range(self.num_dice):
            val = random.randint(1, self.sides)
            if self.reroll is not None:
                # Fix: Allow rerolling if value is in self.reroll (list of failed results)
                reroll_count = 0
                while val in self.reroll and reroll_count < 100:  # prevent infinite loop
                    val = random.randint(1, self.sides)
                    reroll_count += 1
            results.append(val)
        return results