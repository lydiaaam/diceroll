import pytest
from diceroll.dice import Dice
from diceroll.pool import DicePool, DicePoolResult

def test_dicepool_result_methods():
    result = DicePoolResult([3, 4, 5])
    assert result.total() == 12
    assert result.min() == 3
    assert result.max() == 5
    assert repr(result) == '<DicePoolResult results=[3, 4, 5]>'

def test_dicepool_roll():
    dice = Dice(6)
    pool = DicePool(dice, 4)
    result = pool.roll()
    assert isinstance(result, DicePoolResult)
    assert len(result.results) == 4
    for val in result.results:
        assert 1 <= val <= 6
