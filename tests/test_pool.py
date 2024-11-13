import pytest
from diceroll.pool import Pool
from diceroll.dice import Dice
from diceroll.exceptions import DiceRollError

def test_empty_pool_roll():
    pool = Pool([])
    assert pool.roll() == []

def test_add_none_raises():
    pool = Pool([])
    with pytest.raises(ValueError):
        pool.add_die(None)
