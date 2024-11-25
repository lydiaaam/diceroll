import re
from diceroll.dice import Dice

# Existing parse_expression and other code above...

def parse_pool_spec(pool_spec):
    """
    Parse a string like '4d6+2d8' into a dict suitable for DicePool.
    Returns dict: { 'dice': [(4, 6), (2, 8)] }
    """
    dice = []
    for part in pool_spec.split('+'):
        match = re.fullmatch(r'\s*(\d+)d(\d+)\s*', part)
        if not match:
            raise ValueError(f'Invalid dice notation: {part}')
        count, sides = int(match.group(1)), int(match.group(2))
        dice.append((count, sides))
    return { 'dice': dice }
