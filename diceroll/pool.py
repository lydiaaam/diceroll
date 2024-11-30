from .dice import Dice
from .modifiers import apply_modifiers  # Assume modifiers handled in a separate module

class DicePool:
    def __init__(self, dice_list, modifiers=None):
        self.dice_list = dice_list
        self.modifiers = modifiers or []
        self.results = []

    def roll(self):
        self.results = [die.roll() for die in self.dice_list]
        return self._apply_modifiers(self.results)

    def _apply_modifiers(self, results):
        # Now delegates to modifiers module for cleaner code
        return apply_modifiers(results, self.modifiers)

    def total(self):
        if not self.results:
            self.roll()
        return sum(self.results)

    def clear(self):
        self.results.clear()

    def __repr__(self):
        return f"<DicePool dice_list={self.dice_list} modifiers={self.modifiers}>"