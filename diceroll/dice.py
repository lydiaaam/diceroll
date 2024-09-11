import random
from diceroll.exceptions import DiceError

class Die:
    def __init__(self, sides):
        if isinstance(sides, int):
            self.sides = list(range(1, sides + 1))
            self.custom = False
        elif isinstance(sides, (list, tuple)) and all(isinstance(v, int) for v in sides):
            self.sides = list(sides)
            self.custom = True
        else:
            raise DiceError('Invalid die sides: {}'.format(sides))

    def roll(self):
        return random.choice(self.sides)

    def explode(self, result=None):
        if result is None:
            result = self.roll()
        total = result
        results = [result]
        # Exploding condition should check max value for custom dies as well
        while result == max(self.sides):
            result = self.roll()
            total += result
            results.append(result)
        return total, results
