from .dice import Dice
from .exceptions import DiceRollError

class DicePool:
    def __init__(self, dice_list):
        self.dice_list = dice_list  # List of Dice instances
        self.results = []

    def roll_all(self):
        self.results = [die.roll() for die in self.dice_list]
        return self.results

    def reroll(self, condition):
        # Reroll dice that match the condition: condition is a callable that takes a die and a result
        new_results = []
        for die, result in zip(self.dice_list, self.results):
            rerolled_result = result
            if condition(die, result):
                # Fix: rerolls must use the correct die instance, support custom dice
                try:
                    rerolled_result = die.roll()
                except Exception as exc:
                    raise DiceRollError(f"Reroll failed for die {die}: {exc}")
            new_results.append(rerolled_result)
        self.results = new_results
        return self.results