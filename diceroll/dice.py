from typing import List, Any, Sequence
import random

class Die:
    def __init__(self, sides: int):
        if sides < 1:
            raise ValueError('A die must have at least 1 side')
        self.sides = sides

    def roll(self) -> int:
        return random.randint(1, self.sides)

    def __repr__(self):
        return f"Die({self.sides})"

class CustomDie:
    """
    A die whose faces can be any objects, not just numbers.
    Supports weighted or custom face values.
    """
    def __init__(self, faces: Sequence[Any]):
        if not faces or len(faces) < 1:
            raise ValueError('CustomDie must have at least one face')
        self.faces: List[Any] = list(faces)

    def roll(self) -> Any:
        return random.choice(self.faces)

    def all_faces(self) -> List[Any]:
        return self.faces.copy()

    def __repr__(self):
        return f"CustomDie(faces={self.faces})"