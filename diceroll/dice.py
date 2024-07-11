import random
from typing import List, Dict, Any

class Die:
    def __init__(self, sides: int, custom_faces: List[Any] = None):
        self.sides = sides
        self.custom_faces = custom_faces

    def roll(self):
        if self.custom_faces:
            return random.choice(self.custom_faces)
        return random.randint(1, self.sides)

class DiceSet:
    def __init__(self, dice: List[Die]):
        self.dice = dice

    def roll(self) -> List[Any]:
        return [die.roll() for die in self.dice]

    def roll_with_summary(self) -> Dict[str, Any]:
        results = self.roll()
        summary = {
            'results': results,
            'total': sum(result if isinstance(result, int) else 0 for result in results)
        }
        return summary