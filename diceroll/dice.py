from .exceptions import DiceError
from .utils import roll_die, roll_multiple_dice

class Dice:
    def __init__(self, sides):
        if not isinstance(sides, int) or sides < 1:
            raise DiceError("Dice must have at least 1 side.")
        self.sides = sides

    def roll(self):
        return roll_die(self.sides)

    @staticmethod
    def roll_many(sides, count):
        return roll_multiple_dice(sides, count)
