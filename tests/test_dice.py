import pytest
from diceroll.dice import Die
from diceroll.roller import Roller

def test_roll_exploding_no_explosion(monkeypatch):
    die = Die(6)
    r = Roller()
    # monkeypatch die.roll to always return 3
    monkeypatch.setattr(die, 'roll', lambda: 3)
    result = r.roll_exploding(die)
    assert result['rolls'] == [3]
    assert result['explosions'] == 0
    assert result['total'] == 3

def test_roll_exploding_single_explosion(monkeypatch):
    die = Die(6)
    r = Roller()
    sequence = [6, 2]
    monkeypatch.setattr(die, 'roll', lambda: sequence.pop(0))
    result = r.roll_exploding(die)
    assert result['rolls'] == [6, 2]
    assert result['explosions'] == 1
    assert result['total'] == 8

def test_roll_exploding_multiple_explosions(monkeypatch):
    die = Die(6)
    r = Roller()
    sequence = [6, 6, 4]
    monkeypatch.setattr(die, 'roll', lambda: sequence.pop(0))
    result = r.roll_exploding(die)
    assert result['rolls'] == [6, 6, 4]
    assert result['explosions'] == 2
    assert result['total'] == 16
