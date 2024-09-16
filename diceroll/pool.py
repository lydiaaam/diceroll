from .dice import Dice
from .roller import Roller

class Pool:
    def __init__(self, dice_list):
        self.dice_list = dice_list

    def roll(self):
        return [die.roll() for die in self.dice_list]

    def roll_with_advantage(self):
        """
        Rolls each die twice and selects the higher value (advantage).
        """
        results = []
        for die in self.dice_list:
            roll1 = die.roll()
            roll2 = die.roll()
            results.append(max(roll1, roll2))
        return results

    def roll_with_disadvantage(self):
        """
        Rolls each die twice and selects the lower value (disadvantage).
        """
        results = []
        for die in self.dice_list:
            roll1 = die.roll()
            roll2 = die.roll()
            results.append(min(roll1, roll2))
        return results