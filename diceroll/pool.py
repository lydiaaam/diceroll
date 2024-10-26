from typing import List, Optional, Union
from .dice import Dice

class DicePool:
    def __init__(self, dice: List[Dice]):
        self.dice = dice
        self.results: List[int] = []

    def roll(self) -> List[int]:
        self.results = [die.roll() for die in self.dice]
        return self.results

    def add(self, die: Dice) -> None:
        self.dice.append(die)

    def total(self) -> int:
        if not self.results:
            self.roll()
        return sum(self.results)

    def clear(self) -> None:
        self.results = []
    
    def __repr__(self):
        return f"<DicePool dice={self.dice} results={self.results}>"
