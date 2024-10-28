from .dice import Dice

class DicePool:
    def __init__(self, dice_list=None, modifier=0):
        self.dice_list = dice_list or []
        self.modifier = modifier

    def roll(self):
        total = sum(d.roll() for d in self.dice_list)
        return total + self.modifier

    def add_dice(self, dice):
        self.dice_list.append(dice)

    def set_modifier(self, modifier):
        self.modifier = modifier

    def __repr__(self):
        return f"<DicePool dice_list={self.dice_list} modifier={self.modifier}>"
