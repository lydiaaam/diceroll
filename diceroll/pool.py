from typing import List, Optional
from diceroll.dice import Dice

class DicePool:
    def __init__(self, dice: Dice, count: int):
        self.dice = dice
        self.count = count
        self.results: Optional[List[int]] = None

    def roll(self):
        self.results = [self.dice.roll() for _ in range(self.count)]
        return self.results

    def highest(self, n: int) -> List[int]:
        if self.results is None:
            self.roll()
        return sorted(self.results, reverse=True)[:n]

    def lowest(self, n: int) -> List[int]:
        if self.results is None:
            self.roll()
        return sorted(self.results)[:n]
