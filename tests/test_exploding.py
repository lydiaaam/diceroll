import pytest
from diceroll.exploding import ExplodingDice

def test_exploding_dice_basic():
    die = ExplodingDice(6)
    results = die.roll()
    assert isinstance(results, list)
    assert 1 <= results[0]  # Minimum result must be at least 1

# Statistical check to ensure explosion is possible

def test_exploding_dice_can_explode(monkeypatch):
    sequence = [6, 3]
    def fake_randint(a, b):
        return sequence.pop(0)
    monkeypatch.setattr('random.randint', fake_randint)
    die = ExplodingDice(6)
    result = die.roll()[0]
    assert result == 9  # 6 + 3
