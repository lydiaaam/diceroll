import unittest
from diceroll.expr import parse_roll_expression, eval_roll_expression
from diceroll.roller import Roller
from diceroll.exceptions import DiceRollError

class TestExpr(unittest.TestCase):
    def test_parse_basic(self):
        self.assertEqual(parse_roll_expression('2d6'), (2, 6, 0))
        self.assertEqual(parse_roll_expression('d20'), (1, 20, 0))
        self.assertEqual(parse_roll_expression('3d6+2'), (3, 6, 2))
        self.assertEqual(parse_roll_expression('4d4-1'), (4, 4, -1))
        self.assertEqual(parse_roll_expression('dF'), (1, 'F', 0))

    def test_parse_invalid(self):
        with self.assertRaises(DiceRollError):
            parse_roll_expression('foobar')
        with self.assertRaises(DiceRollError):
            parse_roll_expression('3d')

    def test_eval_roll_expression(self):
        roller = Roller(seed=123)
        rolls, total = eval_roll_expression('2d6+3', roller)
        self.assertEqual(len(rolls), 2)
        self.assertEqual(total, sum(rolls) + 3)

if __name__ == "__main__":
    unittest.main()
