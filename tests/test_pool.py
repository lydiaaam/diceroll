import pytest
from diceroll.pool import DicePool
from diceroll.dice import Dice

class MockDice:
    def __init__(self, roll_value):
        self.roll_value = roll_value
    def roll(self):
        return self.roll_value

def test_pool_with_positive_modifier():
    pool = DicePool([MockDice(3), MockDice(4)], modifier=2)
    assert pool.roll() == 9

def test_pool_with_negative_modifier():
    pool = DicePool([MockDice(5), MockDice(2)], modifier=-3)
    assert pool.roll() == 4

def test_set_modifier():
    pool = DicePool([MockDice(1)], modifier=0)
    pool.set_modifier(-1)
    assert pool.roll() == 0
