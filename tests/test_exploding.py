import pytest
from diceroll.exploding import roll_exploding
from diceroll.exceptions import DiceError

def test_basic_exploding_roll(monkeypatch):
    # force dice to roll max value to trigger explosion
    calls = [6, 2]
    monkeypatch.setattr('random.randint', lambda a, b: calls.pop(0))
    result = roll_exploding(6, times=1, explode_on=6)
    assert result == [6, 2]

def test_no_explosion(monkeypatch):
    monkeypatch.setattr('random.randint', lambda a, b: 3)
    result = roll_exploding(6, times=2)
    assert result == [3, 3]

def test_zero_sided_die():
    with pytest.raises(DiceError):
        roll_exploding(0)

def test_negative_sided_die():
    with pytest.raises(DiceError):
        roll_exploding(-4)

def test_explode_on_greater_than_sides():
    with pytest.raises(DiceError):
        roll_exploding(6, times=1, explode_on=7)
