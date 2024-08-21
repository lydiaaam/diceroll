import pytest
from diceroll.dice import Dice
from diceroll.exceptions import DiceRollError

def test_dice_roll_with_modifier():
    dice = Dice(6, modifier=2)
    results = [dice.roll() for _ in range(100)]
    # All rolls should be between 3 and 8
    for val in results:
        assert 3 <= val <= 8

def test_set_modifier():
    dice = Dice(6)
    dice.set_modifier(4)
    values = [dice.roll() for _ in range(50)]
    for value in values:
        assert 5 <= value <= 10

def test_invalid_sides():
    with pytest.raises(DiceRollError):
        Dice(0)