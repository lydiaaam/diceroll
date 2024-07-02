import unittest
from diceroll.dice import Die, CustomDie, AdvantageDie, DisadvantageDie

class TestDie(unittest.TestCase):
    def test_roll_standard_die(self):
        die = Die(6)
        for _ in range(100):
            value = die.roll()
            self.assertIn(value, range(1, 7))

    def test_custom_die(self):
        die = CustomDie([2, 4, 6, 8])
        for _ in range(100):
            value = die.roll()
            self.assertIn(value, [2, 4, 6, 8])

    def test_advantage_die(self):
        adv_die = AdvantageDie(20)
        for _ in range(100):
            result = adv_die.roll()
            self.assertIn(result, range(1, 21))

    def test_disadvantage_die(self):
        disadv_die = DisadvantageDie(20)
        for _ in range(100):
            result = disadv_die.roll()
            self.assertIn(result, range(1, 21))

if __name__ == "__main__":
    unittest.main()
