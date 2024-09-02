from typing import List, Dict, Any
from .dice import Dice

class DicePool:
    def __init__(self):
        self.groups: Dict[str, List[Dice]] = {}
    
    def add(self, group: str, dice: Dice):
        if group not in self.groups:
            self.groups[group] = []
        self.groups[group].append(dice)
    
    def roll(self) -> Dict[str, List[int]]:
        result: Dict[str, List[int]] = {}
        for group, dice_list in self.groups.items():
            result[group] = [d.roll() for d in dice_list]
        return result
    
    def total(self, group: str) -> int:
        if group in self.groups:
            return sum(d.roll() for d in self.groups[group])
        return 0
    
    def clear(self, group: str = None):
        if group is None:
            self.groups.clear()
        else:
            self.groups.pop(group, None)
