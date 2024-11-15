from diceroll.exceptions import DiceRollError

class DiceExpressionParser:
    def __init__(self, expression: str):
        self.expression = expression.strip()

    def parse(self):
        try:
            # Dummy parse function for illustration
            if not self.expression:
                raise ValueError("Expression is empty")
            # Simulate parsing logic. Raise error on illegal chars
            if any(c in self.expression for c in ['!', '@', '#']):
                raise ValueError(f"Invalid character in expression: {self.expression}")
            # successful parsing would return tokenized structure
            return {'expr': self.expression}
        except ValueError as exc:
            raise DiceRollError(f"Failed to parse dice expression: {exc}") from exc

def parse_dice_expression(expression: str):
    parser = DiceExpressionParser(expression)
    return parser.parse()
