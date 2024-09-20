import pytest
from diceroll.dice import Dice
from diceroll.pool import DicePool

class FixedDice:
    def __init__(self, sequence):
        self.sequence = sequence
        self.index = 0
    def roll(self):
        if self.index < len(self.sequence):
            val = self.sequence[self.index]
            self.index += 1
            return val
        return self.sequence[-1]

def test_pool_reroll():
    # Test reroll only exists for exact matches
    die1 = FixedDice([1, 4])
    die2 = FixedDice([2, 3])
    die3 = FixedDice([6, 5])
    pool = DicePool([die1, die2, die3])
    results = pool.roll_all()
    assert results == [1, 2, 6]
    rerolled = pool.reroll(lambda x: x == 1)
    assert rerolled == [4, 2, 6]
    # Only the correct die is rerolled

def test_pool_reroll_none():
    # Test reroll skips None values
    class ErrorDice:
        def roll(self):
            raise Exception()
    die1 = FixedDice([1, 4])
    die2 = ErrorDice()
    die3 = FixedDice([5, 2])
    pool = DicePool([die1, die2, die3])
    results = pool.roll_all()
    # result for die2 should be None
    assert results[1] is None
    rerolled = pool.reroll(lambda x: True)  # reroll all non-Nones
    assert rerolled[1] is None