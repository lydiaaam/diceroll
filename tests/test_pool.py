import pytest
from diceroll.dice import Dice
from diceroll.pool import DicePool

def test_keep_highest():
    dice = Dice(6)
    pool = DicePool(dice, 5)
    results = pool.roll()
    highest = pool.highest(3)
    assert len(highest) == 3
    assert all(x in results for x in highest)


def test_keep_lowest():
    dice = Dice(6)
    pool = DicePool(dice, 4)
    results = pool.roll()
    lowest = pool.lowest(2)
    assert len(lowest) == 2
    assert all(x in results for x in lowest)
