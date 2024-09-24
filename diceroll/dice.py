import random

class Dice:
    def __init__(self, sides):
        if isinstance(sides, int):
            self.sides = list(range(1, sides + 1))
        elif hasattr(sides, '__iter__'):
            self.sides = list(sides)
        else:
            raise ValueError("sides must be an int or iterable of face values")

    def roll(self):
        return random.choice(self.sides)

class CustomDice(Dice):
    def __init__(self, min_val, max_val):
        if min_val > max_val:
            raise ValueError("Minimum value cannot be greater than maximum value.")
        self.min_val = min_val
        self.max_val = max_val
        # Fixed off-by-one: should include max_val
        self.sides = list(range(min_val, max_val + 1))