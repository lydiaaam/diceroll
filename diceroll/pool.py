from .dice import Dice
from .exceptions import DiceRollError

class DicePool:
    def __init__(self, dice_list=None):
        self.dice_list = dice_list if dice_list else []
        self.results = []

    def add_die(self, die):
        self.dice_list.append(die)

    def roll_all(self):
        self.results = []
        for d in self.dice_list:
            try:
                result = d.roll()
            except DiceRollError as e:
                result = None
            self.results.append(result)
        return self.results

    def reroll(self, condition=lambda x: False):
        rerolled_results = []
        for idx, (die, result) in enumerate(zip(self.dice_list, self.results)):
            if result is not None and condition(result):
                rerolled_results.append(die.roll())
            else:
                rerolled_results.append(result)
        self.results = rerolled_results
        return self.results
