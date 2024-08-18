import pytest
from diceroll.pool import DicePool
from diceroll.dice import Dice

class MockCustomDice:
    def __init__(self, value):
        self.value = value
        self.rolled = False
    def roll(self):
        self.rolled = True
        # Just always return 42 for test
        return 42

def test_reroll_with_custom_dice():
    die = Dice(sides=6)
    custom = MockCustomDice(13)
    pool = DicePool([die, custom])
    pool.results = [1, 13]
    results = pool.reroll(lambda die, res: isinstance(die, MockCustomDice) or res == 1)
    assert results[0] != 1  # should have rerolled the d6
    assert results[1] == 42  # rerolled custom die returns 42
    assert custom.rolled is True
