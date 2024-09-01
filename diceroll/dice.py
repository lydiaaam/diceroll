from .utils import random_roll
from .exceptions import DiceError

class Dice:
    def __init__(self, sides):
        if isinstance(sides, int):
            self.sides = list(range(1, sides + 1))
        elif isinstance(sides, (list, tuple)):
            if not sides:
                raise DiceError('Dice must have at least one side')
            self.sides = list(sides)
        else:
            raise DiceError('Invalid sides type')
    
    def roll(self):
        return random_roll(self.sides)

    def __repr__(self):
        return f'<Dice sides={self.sides}>'
