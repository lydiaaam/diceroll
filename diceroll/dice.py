import random

class Dice:
    def __init__(self, sides):
        if sides < 1:
            raise ValueError("Dice must have at least one side.")
        self.sides = sides

    def roll(self):
        # Fix: random.randint is inclusive at both ends; old code used wrong bounds.
        return random.randint(1, self.sides)

    def __repr__(self):
        return f"Dice({self.sides})"