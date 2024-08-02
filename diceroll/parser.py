import re
from .dice import Dice

ROLL_PATTERN = re.compile(r"(\d*)d(\d+)([+-]\d+)?")

def parse_roll_expression(expr):
    """
    Parses a roll expression like '2d6+3' or '1d20-2' and returns a tuple (num_dice, num_sides, modifier).
    """
    expr = expr.replace(" ", "")
    match = ROLL_PATTERN.fullmatch(expr)
    if not match:
        raise ValueError(f"Invalid roll expression: {expr}")
    num_dice = int(match.group(1) or 1)
    num_sides = int(match.group(2))
    modifier_str = match.group(3)
    modifier = int(modifier_str) if modifier_str else 0
    return num_dice, num_sides, modifier

def create_dice_from_expr(expr):
    num_dice, num_sides, modifier = parse_roll_expression(expr)
    return Dice(num_dice, num_sides, modifier)
