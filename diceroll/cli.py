import argparse
import sys
from .roller import roll_dice
from .parser import parse_expression
from .report import generate_report

def main():
    parser = argparse.ArgumentParser(
        prog="diceroll",
        description=(
            "A small Python library to simulate complex dice mechanics. "
            "Supports standard and custom dice, modifiers, and simple probability analysis."
        ),
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument(
        "expr",
        metavar="EXPR",
        type=str,
        help=(
            "Dice expression to roll.\n"
            "Examples:\n"
            "  diceroll '2d6+3'\n"
            "  diceroll '4dF'\n"
            "  diceroll '3d8!+2'\n"
        ),
    )
    parser.add_argument(
        "-r", "--report", action="store_true", help="Generate probability report for the expression.")
    parser.add_argument(
        "-n", type=int, default=1, help="Number of times to roll. Default: 1.")
    args = parser.parse_args()

    expr = parse_expression(args.expr)
    if args.report:
        print(generate_report(expr))
    else:
        results = [roll_dice(expr) for _ in range(args.n)]
        print("Results:", results if args.n > 1 else results[0])

if __name__ == "__main__":
    main()
