from typing import List, Optional, Callable
from .exceptions import InvalidDieException

class Die:
    """Class representing a single die."""

    def __init__(self, sides: int, custom_faces: Optional[List[int]] = None):
        """
        Initialize a Die object.

        Args:
            sides (int): Number of sides on the die.
            custom_faces (Optional[List[int]]): Optional list of custom face values.
        """
        if custom_faces is not None:
            if len(custom_faces) != sides:
                raise InvalidDieException("Number of custom faces must match number of sides.")
            self.faces = custom_faces
        else:
            self.faces = list(range(1, sides + 1))
        self.sides = sides

    def roll(self, rng: Optional[Callable[[], int]] = None) -> int:
        """
        Roll the die, optionally using a custom RNG function.

        Returns:
            int: The result of the roll.
        """
        import random
        rng = rng or random.randrange
        idx = rng(0, self.sides)
        return self.faces[idx]

    def __repr__(self):
        return f"<Die sides={self.sides} faces={self.faces}>"

