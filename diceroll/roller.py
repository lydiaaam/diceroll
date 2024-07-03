from .dice import Dice
from .utils import Modifier

class DiceRoller:
    """
    Handles batch rolling of dice and applies optional modifiers.
    """
    def __init__(self, dice: Dice, n: int = 1, modifiers=None):
        self.dice = dice
        self.n = n
        self.modifiers = modifiers or []

    def roll(self):
        results = [self.dice.roll() for _ in range(self.n)]
        total = sum(results)
        for mod in self.modifiers:
            if isinstance(mod, Modifier):
                total = mod.apply(total)
        return {
            'individual': results,
            'total': total
        }
