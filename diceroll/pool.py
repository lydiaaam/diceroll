from diceroll.dice import Dice, RollResult

class Pool:
    def __init__(self, dice_list=None):
        self.dice_list = dice_list if dice_list is not None else []

    def add_die(self, die: Dice):
        self.dice_list.append(die)
        
    def roll(self):
        if not self.dice_list:
            # Return an empty list of results, not None
            return []
        return [die.roll() for die in self.dice_list]

    def __len__(self):
        return len(self.dice_list)

    def __repr__(self):
        return f"<Pool: {self.dice_list}>"
