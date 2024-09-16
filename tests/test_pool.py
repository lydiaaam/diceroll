import pytest
from diceroll.pool import Pool
from diceroll.dice import Dice

class FixedDice:
    """A mock dice class for deterministic testing."""
    def __init__(self, values):
        self.values = iter(values)
    def roll(self):
        return next(self.values)

def test_roll_with_advantage():
    dice = [FixedDice([3, 5]), FixedDice([2, 4])]
    pool = Pool(dice)
    results = pool.roll_with_advantage()
    # Should select max of (3,5) and (2,4)
    assert results == [5, 4]

def test_roll_with_disadvantage():
    dice = [FixedDice([6, 1]), FixedDice([3, 7])]
    pool = Pool(dice)
    results = pool.roll_with_disadvantage()
    # Should select min of (6,1) and (3,7)
    assert results == [1, 3]