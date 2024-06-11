def expected_value(dice_rolls):
    """
    Calculate the expected value of a list of dice rolls.
    Expects a list of tuples/lists [(sides, count), ...]
    Example: [(6, 2)] for 2d6
    """
    total = 0.0
    for sides, count in dice_rolls:
        total += count * (sides + 1) / 2.0
    return total

def probability_of_sum(target, dice_rolls):
    # Placeholder: To be implemented in future commits
    pass
