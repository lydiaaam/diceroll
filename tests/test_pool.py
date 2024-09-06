import unittest
from diceroll.dice import Dice
from diceroll.pool import DicePool

class TestDicePool(unittest.TestCase):
    def test_pool_basic_modifiers(self):
        die1 = Dice(6)
        die2 = Dice(6)
        pool = DicePool([die1, die2])
        pool.add_modifier('+2')
        # Should be (1d6 + 1d6) + 2, result >= 4
        result = pool.roll()
        self.assertIn('result', result)
        res_val = result['result']
        self.assertGreaterEqual(res_val, 4)
        self.assertLessEqual(res_val, 14)

    def test_pool_negative_modifier(self):
        die = Dice(10)
        pool = DicePool([die], modifiers=['-3'])
        result = pool.roll()
        val = result['result']
        self.assertGreaterEqual(val, -2)
        self.assertLessEqual(val, 7)

    def test_pool_int_modifier(self):
        die = Dice(4)
        pool = DicePool([die], modifiers=[-1])
        result = pool.roll()
        val = result['result']
        self.assertGreaterEqual(val, 0)
        self.assertLessEqual(val, 3)

if __name__ == '__main__':
    unittest.main()
