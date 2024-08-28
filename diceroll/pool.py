from diceroll.dice import Dice
import random

class DicePool:
    def __init__(self, dice, count, explode=False):
        self.dice = dice if isinstance(dice, Dice) else Dice(dice)
        self.count = count
        self.explode = explode

    def roll(self):
        results = []
        for _ in range(self.count):
            results.extend(self._roll_one())
        return results
    
    def _roll_one(self):
        rolls = []
        current = self.dice.roll()
        rolls.append(current)
        if self.explode:
            while current == self.dice.sides:
                current = self.dice.roll()
                rolls.append(current)
                if current != self.dice.sides:
                    break
        return rolls