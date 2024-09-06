from .dice import Dice
from .exceptions import DiceRollError

class DicePool:
    def __init__(self, dice_list=None, modifiers=None):
        self.dice = dice_list or []
        self.modifiers = modifiers or []

    def roll(self):
        rolls = [d.roll() for d in self.dice]
        result = sum(rolls)
        for mod in self.modifiers:
            result = self._apply_modifier(result, mod)
        return {
            'rolls': rolls,
            'result': result,
            'modifiers': self.modifiers
        }

    def add_die(self, die):
        self.dice.append(die)

    def add_modifier(self, modifier):
        self.modifiers.append(modifier)

    def _apply_modifier(self, value, modifier):
        try:
            if callable(modifier):
                return modifier(value)
            elif isinstance(modifier, str):
                if modifier.startswith('+'):
                    return value + int(modifier[1:])
                elif modifier.startswith('-'):
                    return value - int(modifier[1:])
                else:
                    return value
            else:
                # Assume it's an int for add
                return value + int(modifier)
        except (ValueError, TypeError):
            raise DiceRollError(f"Invalid pool modifier: {modifier}")
