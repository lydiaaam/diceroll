from random import randint

class Dice:
    def __init__(self, sides):
        self.sides = sides
    
    def roll(self):
        return randint(1, self.sides)

class ExplodingDice(Dice):
    """
    A dice that 'explodes': when rolled at max value, it rolls again and adds the result.
    Roll can theoretically be infinite, continues as long as max value is rolled.
    """
    def roll(self):
        total = 0
        roll = super().roll()
        total += roll
        while roll == self.sides:
            roll = super().roll()
            total += roll
        return total
