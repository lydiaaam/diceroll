import random

class Dice:
    def __init__(self, sides=6):
        if sides < 1:
            raise ValueError('A die must have at least one side')
        self.sides = sides

    def roll(self):
        # Fix: random.randint(a, b) includes both endpoints, so b should be self.sides
        return random.randint(1, self.sides)
