from .dice import Dice
from .exploding import ExplodingDice
from .exceptions import DiceRollError

class DicePool:
    def __init__(self, dice_specs):
        self.dice = [Dice(*spec) for spec in dice_specs]
        self.last_results = []

    def roll(self):
        self.last_results = [die.roll() for die in self.dice]
        return self.last_results.copy()

    def reroll_all(self):
        rerolled_results = []
        for die in self.dice:
            try:
                rerolled_results.append(die.roll())
            except DiceRollError:
                rerolled_results.append(None)
        self.last_results = rerolled_results
        return rerolled_results.copy()

    def get_results(self):
        # Prevent returning None results from erroneous reroll_all
        return [result for result in self.last_results if result is not None]

    def __len__(self):
        return len(self.dice)
