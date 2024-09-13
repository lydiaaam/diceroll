import unittest
from diceroll.dice import Dice

class TestDice(unittest.TestCase):
    def test_roll_returns_int(self):
        dice = Dice(6)
        result = dice.roll()
        self.assertIsInstance(result, int)
        self.assertTrue(1 <= result <= 6)

    def test_exploding_dice(self):
        # Force a fixed random sequence for predictable test (patch randint if necessary)
        dice = Dice(6, explode_on=6)
        results = dice.roll()
        self.assertIsInstance(results, list)
        for r in results:
            self.assertTrue(1 <= r <= 6)

if __name__ == "__main__":
    unittest.main()
