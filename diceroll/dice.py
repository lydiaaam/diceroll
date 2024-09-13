from random import randint

class Dice:
    def __init__(self, sides, explode_on=None):
        self.sides = sides
        self.explode_on = explode_on

    def roll(self):
        result = randint(1, self.sides)
        results = [result]
        if self.explode_on is not None:
            while result == self.explode_on:
                result = randint(1, self.sides)
                results.append(result)
        return results if self.explode_on is not None else results[0]