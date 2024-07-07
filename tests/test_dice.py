import pytest
from diceroll.dice import Dice, ExplodingDice

def test_basic_dice_roll():
    die = Dice(6)
    for _ in range(10):
        val = die.roll()
        assert 1 <= val <= 6

def test_exploding_dice_basic():
    die = ExplodingDice(4)
    for _ in range(10):
        val = die.roll()
        assert val >= 1  # Should always be at least 1
        # Should be possible up to 4*number_of_explosions, typically capped by max_explosions

def test_exploding_dice_with_limit():
    die = ExplodingDice(6, max_explosions=2)
    for _ in range(10):
        val = die.roll()
        # Possible values 1 (no explosion) .. 6+6+6
        assert 1 <= val <= 18
