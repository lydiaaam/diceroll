import pytest
from diceroll.dice import Dice
from diceroll.roller import roll_dice

class DummyModifier:
    def apply(self, value):
        return value + 1

def test_exploding_dice_basic():
    dice = Dice(1, 6)
    total, rolls = roll_dice(dice, explode=True)
    assert total >= min(rolls)
    assert all(1 <= r <= 6 for r in rolls)
    # Cannot guarantee an explosion, but can check that rolls is not empty
    assert len(rolls) >= 1

def test_exploding_dice_with_modifier():
    dice = Dice(2, 4)
    mod = [DummyModifier()]
    total, rolls = roll_dice(dice, modifiers=mod, explode=True)
    # The dummy modifier adds 1
    assert total >= sum(rolls)
    assert total == sum(rolls) + 1

def test_regular_roll_no_explode():
    dice = Dice(2, 6)
    total, rolls = roll_dice(dice, explode=False)
    assert len(rolls) == 2
    assert all(1 <= r <= 6 for r in rolls)
