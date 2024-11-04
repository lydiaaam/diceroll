import random

def roll_die(sides):
    if hasattr(sides, '__getitem__') and not isinstance(sides, str):
        return random.choice(sides)
    return random.randint(1, sides)

def roll_multiple_dice(sides, count):
    return [roll_die(sides) for _ in range(count)]

def validate_sides(sides):
    if hasattr(sides, '__getitem__') and not isinstance(sides, str):
        if not sides or not all(type(f) in (int, str) for f in sides):
            raise ValueError('Invalid sides/faces for custom die')
    else:
        if not isinstance(sides, int) or sides <= 0:
            raise ValueError('Die sides must be a positive integer')