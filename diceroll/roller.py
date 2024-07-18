from .dice import Dice
from .utils import Modifier
import random

def roll_dice(dice: Dice, modifiers=None, explode=False):
    """
    Roll a Dice object with optional modifiers.
    If explode is True, implements exploding dice (reroll and add if max is rolled).
    """
    total = 0
    rolls = []
    num = dice.num
    mod = modifiers or []
    for _ in range(num):
        roll_total, individual_rolls = _roll_with_explode(dice.sides, explode)
        total += roll_total
        rolls.extend(individual_rolls)
    # Apply modifiers
    for m in mod:
        if isinstance(m, Modifier):
            total = m.apply(total)
    return total, rolls

def _roll_with_explode(sides, explode):
    roll_total = 0
    rolls = []
    last_roll = random.randint(1, sides)
    roll_total += last_roll
    rolls.append(last_roll)
    while explode and last_roll == sides:
        last_roll = random.randint(1, sides)
        roll_total += last_roll
        rolls.append(last_roll)
    return roll_total, rolls
