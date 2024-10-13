import random

def roll_die(sides):
    """Roll a single die with a given number of sides."""
    return random.randint(1, sides)

def roll_multiple_dice(sides, count):
    """Roll multiple dice and return a list of results."""
    return [roll_die(sides) for _ in range(count)]
