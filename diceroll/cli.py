import sys
from diceroll import expr
from diceroll.roller import roll_expression

def main():
    import argparse
    parser = argparse.ArgumentParser(
        description="Roll dice expressions from the command line."
    )
    parser.add_argument('expression', type=str, help='Dice roll expression, e.g. 3d6+2')
    args = parser.parse_args()

    try:
        # Parse and roll the expression
        expr_obj = expr.parse_expression(args.expression)
        result = roll_expression(expr_obj)
        print(f"Rolling '{args.expression}': {result.value}")
        if hasattr(result, 'details'):
            print(f"Details: {result.details}")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
