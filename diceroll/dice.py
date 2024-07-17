from typing import List, Optional
import random

class Die:
    def __init__(self, sides: int = 6, faces: Optional[List[int]] = None):
        if faces:
            self.faces = faces
        else:
            self.faces = list(range(1, sides + 1))
        self.sides = len(self.faces)
    
    def roll(self):
        return random.choice(self.faces)

class DicePool:
    def __init__(self, count: int, sides: int = 6, keep: Optional[int] = None, keep_highest: bool = True):
        self.count = count
        self.sides = sides
        self.keep = keep
        self.keep_highest = keep_highest
        self.die = Die(sides)

    def roll(self):
        rolls = [self.die.roll() for _ in range(self.count)]
        if self.keep is not None and 0 < self.keep < self.count:
            sorted_rolls = sorted(rolls, reverse=self.keep_highest)
            kept = sorted_rolls[:self.keep]
        else:
            kept = rolls
        return {
            'rolls': rolls,
            'kept': kept,
            'total': sum(kept)
        }
