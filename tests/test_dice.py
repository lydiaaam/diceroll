import pytest
from diceroll.dice import Dice

class DummyRandom:
    def __init__(self, sequence):
        self.sequence = sequence
        self.index = 0
    def choice(self, seq):
        if self.index >= len(self.sequence):
            return seq[0]
        self.index += 1
        return self.sequence[self.index - 1]

def test_basic_roll(monkeypatch):
    d = Dice(6)
    # Monkeypatch random.choice to always return 3
    monkeypatch.setattr('random.choice', lambda s: 3)
    assert d.roll() == 3

def test_custom_faces_reroll(monkeypatch):
    seq = [1, 2, 4]
    dummy_random = DummyRandom(seq)
    monkeypatch.setattr('random.choice', dummy_random.choice)
    d = Dice(4, custom_faces=[1, 2, 3, 4], reroll={1, 2})
    assert d.roll() == 4
