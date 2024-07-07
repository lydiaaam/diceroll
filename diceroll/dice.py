import random

class Dice:
    def __init__(self, sides):
        self.sides = sides

    def roll(self):
        return random.randint(1, self.sides)

class ExplodingDice(Dice):
    """
    A die where if the maximum value is rolled, roll again and add.
    Exploding only once per roll by default.
    Use 'max_explosions' to set the limit (`None` for unlimited).
    """
    def __init__(self, sides, max_explosions=None):
        super().__init__(sides)
        self.max_explosions = max_explosions

    def roll(self):
        total = 0
        explosions = 0
        while True:
            value = random.randint(1, self.sides)
            total += value
            if value == self.sides:
                explosions += 1
                if (self.max_explosions is not None and explosions > self.max_explosions):
                    break
                # Continue exploding
            else:
                break
        return total
