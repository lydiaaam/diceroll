import pytest
from diceroll.pool import DicePool

def test_dice_pool_roll_returns_correct_number_of_results():
    pool = DicePool(5, 6)
    results = pool.roll_all()
    assert len(results) == 5
    assert all(1 <= x <= 6 for x in results)

def test_dice_pool_total_with_modifier():
    pool = DicePool(3, 4, modifier=2)
    total = pool.total()
    # each die can roll between 1-4, so sum in [3, 12], plus modifier
    assert 5 <= total <= 14
