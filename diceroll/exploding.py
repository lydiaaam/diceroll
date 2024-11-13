from diceroll.exceptions import DiceError

def roll_exploding(sides, times=1, explode_on=None):
    if sides <= 0:
        raise DiceError('Cannot roll dice with zero or negative sides.')
    if times < 1:
        raise DiceError('Must roll at least once.')
    if explode_on is None:
        explode_on = sides
    elif explode_on > sides:
        raise DiceError('Explosion threshold cannot exceed number of sides.')
    results = []
    for _ in range(times):
        value = _roll_once(sides)
        results.append(value)
        while value == explode_on:
            value = _roll_once(sides)
            results.append(value)
    return results

def _roll_once(sides):
    import random
    return random.randint(1, sides)
