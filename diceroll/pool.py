from .utils import flatten_dice_pools

class DicePool:
    def __init__(self, *dice):
        self.dice = list(dice)

    def add(self, *more_dice):
        self.dice.extend(more_dice)

    def total(self):
        return sum(die.roll() for die in self.dice)

    def flatten(self, other_pools):
        """
        Returns a new DicePool containing all dice from this pool and provided pools.
        """
        all_dice = flatten_dice_pools([self] + list(other_pools))
        return DicePool(*all_dice)
