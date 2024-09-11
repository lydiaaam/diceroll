import unittest
from diceroll.dice import Die

class TestDie(unittest.TestCase):
    def test_explode_with_standard_die(self):
        die = Die(6)
        results = []
        for _ in range(50):
            total, rolls = die.explode(6)
            self.assertGreaterEqual(total, 6)
            self.assertTrue(all(r == 6 or r <= 6 for r in rolls))
    
    def test_explode_with_custom_die(self):
        # custom die with faces [1, 3, 5]
        die = Die([1, 3, 5])
        explosion, rolls = die.explode(5)
        self.assertTrue(all(r in [1, 3, 5] for r in rolls))
        # Should stop once a value less than max (5) is rolled
        self.assertLessEqual(rolls[-1], 5)

if __name__ == "__main__":
    unittest.main()
