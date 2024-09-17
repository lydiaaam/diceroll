from .dice import Dice
from .exceptions import DiceRollError

class DicePool:
    def __init__(self, dice_list):
        self.dice_list = dice_list

    def roll(self):
        return [die.roll() for die in self.dice_list]

    def total(self):
        return sum(self.roll())

    def explode(self, threshold=None):
        """
        Roll all dice. If a die meets or exceeds threshold, roll again and add result.
        threshold: if None, uses the maximum value per die.
        Returns: list of lists, each sublist is the sum of explosions per die.
        """
        results = []
        for die in self.dice_list:
            die_results = []
            roll = die.roll()
            die_results.append(roll)
            max_val = threshold if threshold is not None else die.sides
            while roll >= max_val:
                roll = die.roll()
                die_results.append(roll)
            results.append(die_results)
        return results
