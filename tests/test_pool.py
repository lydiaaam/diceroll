import unittest
from diceroll.dice import Dice
from diceroll.pool import DicePool

class TestDicePool(unittest.TestCase):
    def test_add_and_roll(self):
        pool = DicePool()
        pool.add('attack', Dice(6))
        pool.add('attack', Dice(8))
        pool.add('defense', Dice(4))
        result = pool.roll()
        self.assertIn('attack', result)
        self.assertIn('defense', result)
        self.assertEqual(len(result['attack']), 2)
        self.assertEqual(len(result['defense']), 1)
        for val in result['attack']:
            self.assertTrue(1 <= val <= 8)
        for val in result['defense']:
            self.assertTrue(1 <= val <= 4)
    
    def test_total(self):
        pool = DicePool()
        pool.add('A', Dice(6))
        pool.add('A', Dice(6))
        t = pool.total('A')
        self.assertTrue(2 <= t <= 12)
    
    def test_clear(self):
        pool = DicePool()
        pool.add('foo', Dice(6))
        pool.clear('foo')
        self.assertNotIn('foo', pool.groups)
        pool.add('bar', Dice(6))
        pool.clear()
        self.assertEqual(len(pool.groups), 0)

if __name__ == '__main__':
    unittest.main()
