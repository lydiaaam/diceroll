import random
from typing import List, Optional, Callable, Any

class Die:
    def __init__(self, faces: List[Any]):
        self.faces = faces
    
    def roll(self) -> Any:
        return random.choice(self.faces)

class CustomDie(Die):
    def __init__(self, faces: List[Any], reroll_condition: Optional[Callable[[Any], bool]] = None):
        super().__init__(faces)
        self.reroll_condition = reroll_condition

    def roll(self) -> Any:
        result = super().roll()
        if self.reroll_condition:
            # Fix: prevent infinite reroll by limiting attempts
            attempts = 0
            max_attempts = 100
            while self.reroll_condition(result):
                result = super().roll()
                attempts += 1
                if attempts >= max_attempts:
                    break
        return result
