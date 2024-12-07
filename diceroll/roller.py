from .parser import parse_expression
from .dice import roll_standard_dice, roll_custom_dice


def roll_dice(expr):
    """
    Roll dice according to the parsed or raw dice expression.
    Accepts a string expression or a parsed expression object.
    Returns the roll result as an integer or custom type.
    """
    if isinstance(expr, str):
        expr = parse_expression(expr)
    # This is a placeholder. The actual dispatch is more complex in impl.
    if hasattr(expr, 'is_custom') and expr.is_custom:
        return roll_custom_dice(expr)
    else:
        return roll_standard_dice(expr)
