import unittest
from diceroll.parser import parse_roll_expression

class TestParseRollExpression(unittest.TestCase):
    def test_positive_modifier(self):
        self.assertEqual(parse_roll_expression('2d6+3'), (2, 6, 3))

    def test_negative_modifier(self):
        self.assertEqual(parse_roll_expression('1d20-2'), (1, 20, -2))

    def test_no_modifier(self):
        self.assertEqual(parse_roll_expression('4d8'), (4, 8, 0))

    def test_single_die(self):
        self.assertEqual(parse_roll_expression('d12+1'), (1, 12, 1))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            parse_roll_expression('badexpr')

if __name__ == '__main__':
    unittest.main()