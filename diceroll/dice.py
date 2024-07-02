import random

class Die:
    def __init__(self, sides):
        self.sides = sides

    def roll(self):
        return random.randint(1, self.sides)

class CustomDie(Die):
    def __init__(self, faces):
        self.faces = faces
        self.sides = len(faces)

    def roll(self):
        return random.choice(self.faces)

class AdvantageDie(Die):
    """
    Roll two d20s and return the higher result (advantage, D&D 5e).
    """
    def __init__(self, sides=20):
        super().__init__(sides)

    def roll(self):
        first = super().roll()
        second = super().roll()
        return max(first, second)

class DisadvantageDie(Die):
    """
    Roll two d20s and return the lower result (disadvantage, D&D 5e).
    """
    def __init__(self, sides=20):
        super().__init__(sides)

    def roll(self):
        first = super().roll()
        second = super().roll()
        return min(first, second)