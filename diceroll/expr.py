import re
from .dice import Dice
from .roller import Roller
from .exceptions import DiceRollError

EXPR_PATTERN = re.compile(r"([0-9]*)d([0-9]+|F)([+-][0-9]+)?")

def parse_roll_expression(expr: str):
    """
    Parses a dice roll expression string such as '2d6+1' or 'd20-2'.
    Returns (number, sides, modifier) tuple.
    """
    match = EXPR_PATTERN.fullmatch(expr.replace(' ', ''))
    if not match:
        raise DiceRollError(f"Invalid dice expression: {expr}")

    num, sides, modifier = match.groups()
    num = int(num) if num else 1
    if sides == 'F':
        sides = 'F'
    else:
        sides = int(sides)
    mod = int(modifier or 0)
    return num, sides, mod

def eval_roll_expression(expr: str, roller: Roller = None):
    """
    Parses and evaluates a roll expression, returning (rolls, total)
    """
    num, sides, mod = parse_roll_expression(expr)
    dice = Dice(sides, num=num)
    roll_engine = roller or Roller()
    rolls = roll_engine.roll(dice)
    total = sum(rolls) + mod
    return rolls, total
