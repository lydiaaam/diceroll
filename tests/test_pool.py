import pytest
from diceroll.dice import Dice
from diceroll.pool import DicePool

class DummyDice:
    def __init__(self, rolls):
        self.rolls = rolls
        self.idx = 0
        self.sides = 6
    def roll(self):
        val = self.rolls[self.idx]
        self.idx += 1
        return val

def test_explode_no_explosion():
    pool = DicePool([DummyDice([2])])
    results = pool.explode()
    assert results == [[2]]

def test_explode_single_explosion():
    pool = DicePool([DummyDice([6, 3])])
    results = pool.explode()
    assert results == [[6, 3]]

def test_explode_multiple_dice_mixed():
    dice = [DummyDice([6, 2]), DummyDice([5]), DummyDice([6, 6, 1])]
    pool = DicePool(dice)
    results = pool.explode()
    assert results == [[6, 2], [5], [6, 6, 1]]

def test_explode_with_threshold():
    pool = DicePool([DummyDice([4, 1]), DummyDice([3])])
    results = pool.explode(threshold=4)
    assert results == [[4, 1], [3]]
