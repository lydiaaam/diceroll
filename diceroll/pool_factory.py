from diceroll.pool import DicePool
from diceroll.parser import parse_pool_spec

def create_pool(pool_spec):
    spec = parse_pool_spec(pool_spec)
    return DicePool(**spec)
