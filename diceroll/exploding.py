from .dice import Dice
import random

class ExplodingDice(Dice):
    """
    A dice that explodes (is rolled again and added) when its maximum value appears.
    For example, in 'd6!', roll a d6 and roll it again if 6 comes up, adding to the total, repeat as long as max is rolled.
    """
    def __init__(self, sides, times=1):
        super().__init__(sides, times)

    def roll(self):
        results = []
        for _ in range(self.times):
            subtotal = 0
            while True:
                roll = random.randint(1, self.sides)
                subtotal += roll
                if roll != self.sides:
                    break
            results.append(subtotal)
        return results
