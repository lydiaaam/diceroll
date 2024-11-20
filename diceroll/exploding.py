from .dice import Dice

class ExplodingDice:
    def __init__(self, dice, threshold=None, max_explosions=100):
        self.dice = dice if isinstance(dice, Dice) else Dice.parse(dice)
        self.threshold = threshold if threshold is not None else self.dice.sides
        self.max_explosions = max_explosions

    def roll(self):
        total = 0
        explosions = 0
        rolls = []
        while True:
            value = self.dice.roll()
            rolls.append(value)
            total += value
            if value >= self.threshold and explosions < self.max_explosions:
                explosions += 1
                continue
            break
        return total, rolls
