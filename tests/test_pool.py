import unittest
from diceroll.pool import DicePool
from diceroll.dice import Dice

class TestDicePool(unittest.TestCase):
    def test_roll_and_total(self):
        pool = DicePool([Dice(6), Dice(6)])
        results = pool.roll()
        self.assertEqual(len(results), 2)
        total = pool.total()
        self.assertTrue(total >= 2 and total <= 12)

    def test_add_dice(self):
        pool = DicePool([])
        d = Dice(8)
        pool.add(d)
        self.assertEqual(len(pool.dice), 1)

    def test_clear(self):
        pool = DicePool([Dice(4)])
        pool.roll()
        pool.clear()
        self.assertEqual(pool.results, [])

if __name__ == "__main__":
    unittest.main()
