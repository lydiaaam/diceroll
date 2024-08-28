import pytest
from diceroll.pool import DicePool
from diceroll.dice import Dice

def test_dicepool_basic_roll():
    pool = DicePool(6, 5)
    results = pool.roll()
    assert len(results) == 5
    assert all(1 <= r <= 6 for r in results)

def test_dicepool_explode():
    fake_d6 = Dice(6)
    fake_d6.roll = lambda: 6  # always explode
    pool = DicePool(fake_d6, 2, explode=True)
    results = pool.roll()
    # Both dice should explode at least once
    assert len(results) >= 4  # 2 dice rolled, both explode at least once
    assert all(r == 6 for r in results[:4])