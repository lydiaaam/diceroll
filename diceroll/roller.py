import random

def roll_die(sides):
    """Roll a standard n-sided die."""
    if sides < 1:
        raise ValueError("A die must have at least one side.")
    return random.randint(1, sides)

def roll_custom_die(faces):
    """Roll a die with arbitrary faces (e.g. custom labels or values)."""
    if not faces:
        raise ValueError("Custom die must have at least one face.")
    return random.choice(faces)
