import pytest
from diceroll.dice import Dice

def test_dice_roll_range():
    d = Dice(6)
    outcomes = set(d.roll() for _ in range(1000))
    # Ensure all outcomes are possible
    assert outcomes == set(range(1, 7))

def test_invalid_dice_sides():
    with pytest.raises(ValueError):
        Dice(0)

def test_dice_repr():
    d = Dice(10)
    assert repr(d) == "Dice(10)"