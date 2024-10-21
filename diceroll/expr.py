import re
from .exceptions import DiceRollError

class DiceExpr:
    """
    Represents a dice expression and provides parsing utilities.
    For example: '2d6 + 3', 'd20-1', or custom dice expressions.
    """

    DICE_REGEX = re.compile(r"(?P<count>\d*)d(?P<sides>\d+)(?P<mod>[+-]\d+)?")
    
    def __init__(self, expr):
        """
        Initialize a DiceExpr with the given string expression.
        Args:
            expr (str): The dice expression to be parsed, e.g., '2d6+1'.
        """
        self.expr = expr
        self.tokens = self.parse(expr)

    def parse(self, expr):
        """
        Parse the dice expression into structured tokens.
        Args:
            expr (str): The dice expression as a string.
        Returns:
            dict: A dictionary with count, sides, and modifier as integers.
        Raises:
            DiceRollError: If the expression cannot be parsed.
        """
        match = self.DICE_REGEX.fullmatch(expr.replace(" ", ""))
        if not match:
            raise DiceRollError(f"Could not parse dice expression: '{expr}'")
        count = int(match.group('count')) if match.group('count') else 1
        sides = int(match.group('sides'))
        mod = int(match.group('mod')) if match.group('mod') else 0
        return {'count': count, 'sides': sides, 'mod': mod}

    def __repr__(self):
        return f"<DiceExpr expr='{self.expr}'>"
