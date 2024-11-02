import pytest
from diceroll.pool import DicePool
from diceroll.dice import Dice
from diceroll.exceptions import DiceRollError

def test_reroll_all_handles_exceptions():
    class BadDice:
        def roll(self):
            raise DiceRollError("Invalid die")

    pool = DicePool([(6, 1)])
    # Monkeypatch pool's dice attribute to include BadDice
    pool.dice.append(BadDice())

    results = pool.reroll_all()
    # The last result should be None due to BadDice
    assert results[-1] is None
    results_filtered = pool.get_results()
    # get_results should not contain None
    assert None not in results_filtered
    # Only the real dice's result remains
    assert len(results_filtered) == len(pool.dice) - 1