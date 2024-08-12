from .dice import Dice
from .roller import Roller

class DicePool:
    def __init__(self, num_dice, sides, modifier=0):
        self.num_dice = num_dice
        self.sides = sides
        self.modifier = modifier
        self.dice = [Dice(sides) for _ in range(num_dice)]
    
    def roll_all(self):
        results = [die.roll() for die in self.dice]
        return results

    def total(self):
        results = self.roll_all()
        return sum(results) + self.modifier

    def __repr__(self):
        return f'<DicePool: {self.num_dice}d{self.sides}{f"+{self.modifier}" if self.modifier else ""}>'
