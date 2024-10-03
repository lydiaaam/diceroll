from .dice import Dice
from .exceptions import DiceRollError

class DicePoolResult:
    def __init__(self, results):
        self.results = results  # List of individual roll results (list of ints)

    def total(self):
        return sum(self.results)

    def min(self):
        return min(self.results)

    def max(self):
        return max(self.results)

    def __repr__(self):
        return f"<DicePoolResult results={self.results}>"

class DicePool:
    def __init__(self, dice, count):
        if not isinstance(dice, Dice):
            raise ValueError("dice must be an instance of Dice")
        self.dice = dice
        self.count = count

    def roll(self):
        results = []
        for _ in range(self.count):
            try:
                results.append(self.dice.roll())
            except DiceRollError:
                # Optionally log or handle roll error
                results.append(None)
        return DicePoolResult(results)
