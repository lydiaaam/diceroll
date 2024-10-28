import pytest
from diceroll.pool import Pool
from diceroll.dice import Dice, CustomDice

class DummyCustomDice(CustomDice):
    def __init__(self, count):
        self.count = count
        self.sides = [1, 2, 3]

    def roll(self):
        return 1  # deterministic for test

def test_pool_respects_custom_dice_count():
    custom = DummyCustomDice(3)
    pool = Pool(dice_list=[custom])
    result = pool.roll()
    assert len(result) == 3
    assert result == [1, 1, 1]

def test_pool_rolls_mixed_dice():
    d6 = Dice(count=2, sides=6)
    custom = DummyCustomDice(2)
    pool = Pool(dice_list=[d6, custom])
    # Result will have 2 Dice and 2 custom dice results
    result = pool.roll()
    assert len(result) == 4