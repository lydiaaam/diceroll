from diceroll.roller import roll_die

class Die:
    def __init__(self, sides):
        self.sides = sides

    def roll(self):
        return roll_die(self.sides)

class CustomDie(Die):
    def __init__(self, faces):
        self.faces = list(faces)
        self.sides = len(faces)

    def roll(self):
        from diceroll.roller import roll_custom_die
        return roll_custom_die(self.faces)
