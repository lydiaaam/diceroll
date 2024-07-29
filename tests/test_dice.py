import unittest
from diceroll.dice import Dice
from diceroll.roller import roll_pool

class TestRollPool(unittest.TestCase):
    def test_pool_sum(self):
        dice = [Dice(6) for _ in range(3)]
        result = roll_pool(dice, modifier=2, aggregation='sum')
        self.assertEqual(len(result['rolls']), 3)
        self.assertIsInstance(result['result'], int)
        self.assertGreaterEqual(result['result'], 5) # min roll 1+1+1+2
        self.assertLessEqual(result['result'], 20)   # max roll 6+6+6+2

    def test_pool_max(self):
        dice = [Dice(8) for _ in range(4)]
        result = roll_pool(dice, aggregation='max')
        self.assertEqual(len(result['rolls']), 4)
        self.assertIsInstance(result['result'], int)
        self.assertIn(result['result'], result['rolls'])
        self.assertGreaterEqual(result['result'], 1)
        self.assertLessEqual(result['result'], 8)

    def test_pool_min(self):
        dice = [Dice(10), Dice(10)]
        result = roll_pool(dice, aggregation='min')
        self.assertEqual(len(result['rolls']), 2)
        self.assertIsInstance(result['result'], int)
        self.assertEqual(result['result'], min(result['rolls']))

    def test_invalid_aggregation(self):
        dice = [Dice(6)]
        with self.assertRaises(ValueError):
            roll_pool(dice, aggregation='average')
