import pytest
from diceroll.dice import Dice

def test_default_die_roll_range():
    d6 = Dice()
    for _ in range(100):
        result = d6.roll()
        assert 1 <= result <= 6

def test_custom_die_roll_range():
    d20 = Dice(20)
    for _ in range(100):
        result = d20.roll()
        assert 1 <= result <= 20

def test_invalid_sides():
    with pytest.raises(ValueError):
        Dice(0)
