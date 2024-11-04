from .utils import roll_die, roll_multiple_dice, validate_sides

class Die:
    def __init__(self, sides):
        validate_sides(sides)
        self.sides = sides

    def roll(self):
        return roll_die(self.sides)

    def __repr__(self):
        return f"Die(sides={self.sides})"

class CustomDie(Die):
    def __init__(self, faces):
        if not faces or not all(type(f) in (int, str) for f in faces):
            raise ValueError("CustomDie requires a non-empty list of faces (ints or strs)")
        self.faces = faces
        super().__init__(len(faces))

    def roll(self):
        return roll_die(self.faces)

    def __repr__(self):
        return f"CustomDie(faces={self.faces})"