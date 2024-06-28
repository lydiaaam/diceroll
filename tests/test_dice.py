import unittest
from diceroll.dice import StandardDie, CustomDie

class TestStandardDie(unittest.TestCase):
    def test_roll_range(self):
        die = StandardDie(sides=6)
        results = [die.roll() for _ in range(100)]
        for result in results:
            self.assertIn(result, range(1, 7))

class TestCustomDie(unittest.TestCase):
    def test_custom_faces(self):
        die = CustomDie(faces=[1, 3, 5, 7])
        results = [die.roll() for _ in range(100)]
        for result in results:
            self.assertIn(result, [1, 3, 5, 7])

if __name__ == '__main__':
    unittest.main()
