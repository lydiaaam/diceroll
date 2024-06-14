import random

class Die:
    def __init__(self, sides):
        if sides < 1:
            raise ValueError("A die must have at least one side.")
        self.sides = sides

    def roll(self):
        return random.randint(1, self.sides)

class CustomDie:
    """
    A die with custom faces, which can be any values (not just integers).
    For example: faces=['success', 'fail', 'blank', 'success']
    """
    def __init__(self, faces):
        if not faces or len(faces) == 0:
            raise ValueError("A custom die must have at least one face.")
        self.faces = list(faces)

    def roll(self):
        return random.choice(self.faces)
