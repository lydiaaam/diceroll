from .pool import DicePool
from .dice import Dice
from .parser import DiceExpressionParser

def create_pool(expression: str) -> DicePool:
    """
    Factory function to create a DicePool from an expression string.
    Args:
        expression (str): The dice expression.
    Returns:
        DicePool: A pool of dice based on the expression.
    """
    parser = DiceExpressionParser()
    parsed = parser.parse(expression)
    pool = DicePool()
    for die_spec in parsed['dice']:
        die = Dice(die_spec['sides'], die_spec.get('count', 1))
        pool.add_die(die)
    for modifier in parsed.get('modifiers', []):
        pool.add_modifier(modifier)
    return pool
