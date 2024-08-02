import random
from typing import List, Optional

class StandardDie:
    def __init__(self, sides: int):
        if sides < 1:
            raise ValueError("A die must have at least one side.")
        self.sides = sides

    def roll(self) -> int:
        return random.randint(1, self.sides)

    def explode_roll(self) -> List[int]:
        """
        Roll the die with the 'exploding' mechanic: each time the maximum number is rolled,
        roll again and add to results. Returns a list of roll results.
        """
        results = []
        roll = self.roll()
        results.append(roll)
        while roll == self.sides:
            roll = self.roll()
            results.append(roll)
        return results

class CustomDie:
    def __init__(self, faces: List[int]):
        if not faces:
            raise ValueError("Custom die must have at least one face.")
        self.faces = faces

    def roll(self) -> int:
        return random.choice(self.faces)

    def explode_roll(self) -> List[int]:
        """
        Exploding mechanic for custom dice. Explodes if the highest face is rolled.
        """
        results = []
        max_face = max(self.faces)
        roll = self.roll()
        results.append(roll)
        while roll == max_face:
            roll = self.roll()
            results.append(roll)
        return results
