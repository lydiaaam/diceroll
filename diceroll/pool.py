from .dice import Dice
from .exceptions import DiceRollError

class Pool:
    def __init__(self, dice_list):
        self.dice_list = dice_list or []

    def roll(self):
        if not self.dice_list:
            return []
        results = []
        for die in self.dice_list:
            try:
                results.append(die.roll())
            except Exception as e:
                raise DiceRollError(f"Error rolling die in pool: {e}")
        return results

    def add_die(self, die):
        if die is None:
            raise ValueError("Cannot add None as a die to the pool.")
        self.dice_list.append(die)
