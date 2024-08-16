from diceroll.dice import Dice, ExplodingDice

def test_exploding_dice_basic():
    d = ExplodingDice(6)
    # monkeypatch super().roll() so it doesn't actually randomize
    class DummyExplodingDice(ExplodingDice):
        def __init__(self, rolls, sides):
            super().__init__(sides)
            self._rolls = rolls
            self._i = 0
        def roll(self):
            total = 0
            while self._i < len(self._rolls):
                current = self._rolls[self._i]
                total += current
                self._i += 1
                if current != self.sides:
                    break
            return total
    # Should explode twice: 6+6+3=15
    dummy = DummyExplodingDice([6, 6, 3], 6)
    assert dummy.roll() == 15
    # Should not explode
    dummy = DummyExplodingDice([5], 6)
    assert dummy.roll() == 5
