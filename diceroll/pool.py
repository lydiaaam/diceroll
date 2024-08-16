from .exceptions import PoolError, InvalidPoolSpecification
from .dice import Dice

class DicePool:
    def __init__(self, dice_list):
        if not dice_list or not all(isinstance(d, Dice) for d in dice_list):
            raise InvalidPoolSpecification("All pool members must be Dice instances.")
        self.dice_list = dice_list

    def roll_all(self):
        return [dice.roll() for dice in self.dice_list]
