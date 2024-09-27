from .dice import Dice

class DicePool:
    def __init__(self, dice_list):
        if not isinstance(dice_list, list) or not all(isinstance(d, Dice) for d in dice_list):
            raise ValueError("dice_list must be a list of Dice objects")
        self.dice_list = dice_list

    def roll(self):
        """
        Roll all dice in the pool once and return a list of roll results.
        """
        return [die.roll() for die in self.dice_list]

    def total(self):
        """
        Return the sum of the current roll results.
        """
        return sum(die.last_result for die in self.dice_list if hasattr(die, 'last_result'))

    def __repr__(self):
        return f"<DicePool with {len(self.dice_list)} dice>"
