from .exceptions import DiceError, InvalidDiceSpecification

class Dice:
    def __init__(self, sides):
        if not isinstance(sides, int) or sides < 2:
            raise InvalidDiceSpecification(f"Invalid sides for Dice: {sides}")
        self.sides = sides

    def roll(self):
        import random
        return random.randint(1, self.sides)
