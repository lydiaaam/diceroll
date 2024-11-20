import pytest
from diceroll.exploding import ExplodingDice
from diceroll.dice import Dice

class FixedDice:
    def __init__(self, value):
        self.value = value
        self.sides = value
    def roll(self):
        return self.value


def test_exploding_dice_stops_when_below_threshold():
    d = FixedDice(5)
    exp = ExplodingDice(d, threshold=6)
    total, rolls = exp.roll()
    assert total == 5
    assert rolls == [5]

def test_exploding_dice_explodes_on_threshold():
    d = FixedDice(6)
    exp = ExplodingDice(d, threshold=6, max_explosions=3)
    total, rolls = exp.roll()
    assert total == 6 * 4
    assert len(rolls) == 4

def test_exploding_dice_max_explosions():
    d = FixedDice(6)
    exp = ExplodingDice(d, threshold=6, max_explosions=2)
    total, rolls = exp.roll()
    assert total == 6 * 3
    assert len(rolls) == 3
