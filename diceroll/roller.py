from .dice import Die
from .utils import ensure_iterable

class Roller:
    def __init__(self):
        pass

    def roll(self, dice, modifier=0):
        results = []
        for die in ensure_iterable(dice):
            result = die.roll()
            results.append(result)
        total = sum(results) + modifier
        return {
            'results': results,
            'modifier': modifier,
            'total': total
        }

    def roll_exploding(self, die, max_explosions=10):
        """
        Roll a die with the exploding dice mechanic. If the highest value is rolled,
        roll again and add the result. This repeats up to max_explosions times.

        die: a Die instance
        max_explosions: to prevent infinite loops
        Returns: dict with individual rolls, explosion count and total
        """
        rolls = []
        explosion_count = 0
        result = die.roll()
        rolls.append(result)
        while result == die.sides and explosion_count < max_explosions:
            explosion_count += 1
            result = die.roll()
            rolls.append(result)
        return {
            'rolls': rolls,
            'explosions': explosion_count,
            'total': sum(rolls)
        }
