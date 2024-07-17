import unittest
from diceroll.dice import Die, DicePool

class TestDicePool(unittest.TestCase):
    def test_pool_keep_highest(self):
        pool = DicePool(count=5, sides=6, keep=3, keep_highest=True)
        result = pool.roll()
        self.assertEqual(len(result['rolls']), 5)
        self.assertEqual(len(result['kept']), 3)
        self.assertTrue(all(r in range(1, 7) for r in result['rolls']))

    def test_pool_keep_lowest(self):
        pool = DicePool(count=4, sides=8, keep=2, keep_highest=False)
        result = pool.roll()
        self.assertEqual(len(result['rolls']), 4)
        self.assertEqual(len(result['kept']), 2)
        self.assertTrue(all(r in range(1, 9) for r in result['rolls']))

    def test_pool_no_keep(self):
        pool = DicePool(count=3, sides=10)
        result = pool.roll()
        self.assertEqual(len(result['rolls']), 3)
        self.assertEqual(len(result['kept']), 3)

if __name__ == "__main__":
    unittest.main()
