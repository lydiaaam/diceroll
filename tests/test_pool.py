import pytest
from diceroll.pool import DicePool

class DummyRandom:
    """Helper class to replace random.randint for deterministic tests."""
    def __init__(self, values):
        self.values = values
        self.index = 0
    def randint(self, a, b):
        val = self.values[self.index % len(self.values)]
        self.index += 1
        return val

def test_reroll_fix(monkeypatch):
    # Simulate rolling 2d6, rerolling any 1s
    seq = [1, 4, 1, 6] # should reroll both 1s: first to 4, 2nd to 6
    monkeypatch.setattr('random.randint', DummyRandom(seq).randint)
    pool = DicePool(num_dice=2, sides=6, reroll=[1])
    result = pool.roll()
    # Both dice should be rerolled: [4, 6] (from test sequence above)
    assert result == [4, 6]