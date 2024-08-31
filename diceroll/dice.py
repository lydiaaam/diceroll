import random
from typing import List, Optional, Any
from diceroll.exceptions import DiceError

class Die:
    def __init__(self, sides: int, labels: Optional[List[Any]] = None):
        if sides <= 0:
            raise DiceError("Die must have more than zero sides.")
        self.sides = sides
        self.labels = labels if labels else list(range(1, sides + 1))
        if len(self.labels) != self.sides:
            raise DiceError("Number of labels must match number of sides.")

    def roll(self) -> Any:
        return random.choice(self.labels)

    def __repr__(self):
        return f'<Die d{self.sides}>'

class DiceRoll:
    def __init__(self, count: int, die: Die):
        if count <= 0:
            raise DiceError("Must roll at least one die.")
        self.count = count
        self.die = die

    def roll_all(self) -> List[Any]:
        return [self.die.roll() for _ in range(self.count)]

    def total(self) -> int:
        # Only sum integers, ignore for custom labels
        results = self.roll_all()
        if not all(isinstance(r, int) for r in results):
            raise DiceError("Cannot compute total, die faces are not all integers.")
        return sum(results)

    def __repr__(self):
        return f'<DiceRoll {self.count}x {repr(self.die)}>'
