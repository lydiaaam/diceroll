import random

class Dice:
    def __init__(self, sides):
        self.sides = sides

    def roll(self):
        return random.randint(1, self.sides)

    def __repr__(self):
        return f"Dice({self.sides})"


class CustomDice(Dice):
    def __init__(self, faces):
        self.faces = list(faces)

    def roll(self):
        return random.choice(self.faces)

    def __repr__(self):
        return f"CustomDice({self.faces})"


class AdvantageRoll:
    """Rolls a die twice and takes the higher value (advantage rules)."""
    def __init__(self, dice):
        self.dice = dice

    def roll(self):
        first = self.dice.roll()
        second = self.dice.roll()
        return max(first, second)

    def __repr__(self):
        return f"AdvantageRoll({repr(self.dice)})"


class DisadvantageRoll:
    """Rolls a die twice and takes the lower value (disadvantage rules)."""
    def __init__(self, dice):
        self.dice = dice

    def roll(self):
        first = self.dice.roll()
        second = self.dice.roll()
        return min(first, second)

    def __repr__(self):
        return f"DisadvantageRoll({repr(self.dice)})"
