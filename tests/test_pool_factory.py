import pytest
from diceroll.pool_factory import DicePoolFactory
from diceroll.pool import DicePool


def test_create_standard_pool():
    pool = DicePoolFactory.create([{'type': 'standard', 'sides': 6, 'count': 2}])
    assert isinstance(pool, DicePool)
    assert len(pool.dice) == 2
    assert all(getattr(die, 'sides', None) == 6 for die in pool.dice)

def test_create_mixed_pool():
    conf = [
        {'type': 'standard', 'sides': 8, 'count': 1},
        {'type': 'custom', 'weights': [1,2,1], 'count': 2}
    ]
    pool = DicePoolFactory.create(conf)
    assert isinstance(pool, DicePool)
    assert len(pool.dice) == 3
    assert pool.dice[0].sides == 8
    assert hasattr(pool.dice[1], 'weights')
    assert hasattr(pool.dice[2], 'weights')


def test_invalid_type_raises():
    conf = [{'type': 'banana', 'count': 1, 'sides': 6}]
    with pytest.raises(ValueError):
        DicePoolFactory.create(conf)
