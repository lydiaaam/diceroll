import pytest
from diceroll.dice import Die

def test_die_roll_with_explode(monkeypatch):
    sequence = [6, 6, 2]
    def fake_randint(a, b):
        return sequence.pop(0)
    monkeypatch.setattr('random.randint', fake_randint)
    die = Die(6, explode=True)
    results = die.roll()
    assert results == [6,6,2]

def test_die_roll_no_explode_when_not_max(monkeypatch):
    sequence = [5]
    def fake_randint(a, b):
        return sequence.pop(0)
    monkeypatch.setattr('random.randint', fake_randint)
    die = Die(6, explode=True)
    results = die.roll()
    assert results == [5]  # Only one roll, no explosion
