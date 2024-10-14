from .pool import DicePool
from .dice import StandardDie, CustomDie
from .exceptions import DiceRollException

def create_pool(dice_specs, modifiers=None):
    """
    Factory function to create a DicePool from specifications.
    dice_specs: List of (sides or faces, count, die_type) tuples, where die_type is 'standard' or 'custom'.
    modifiers: Optional list of integer modifiers to apply to each roll.
    """
    if modifiers is None:
        modifiers = []
    dice = []
    for spec in dice_specs:
        try:
            faces, count, die_type = spec
            for _ in range(count):
                if die_type == 'standard':
                    dice.append(StandardDie(faces))
                elif die_type == 'custom':
                    dice.append(CustomDie(faces))
                else:
                    raise DiceRollException(f"Unknown die type '{die_type}'")
        except Exception as e:
            raise DiceRollException(f"Invalid dice spec {spec}: {e}")
    return DicePool(dice=dice, modifiers=modifiers)
