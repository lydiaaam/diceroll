from .dice import Dice


def roll_pool(dice_list, modifier=0, aggregation='sum'):
    """
    Roll a pool of dice and aggregate the results.

    Parameters:
        dice_list (list): List of Dice objects.
        modifier (int, optional): Value to add to the aggregated result.
        aggregation (str, optional): Aggregation method: 'sum', 'max', 'min'. Default is 'sum'.
    Returns:
        dict: { 'rolls': [int, ...], 'result': int }
    """
    rolls = [die.roll() for die in dice_list]

    if aggregation == 'sum':
        result = sum(rolls)
    elif aggregation == 'max':
        result = max(rolls)
    elif aggregation == 'min':
        result = min(rolls)
    else:
        raise ValueError(f"Unknown aggregation: {aggregation}")

    result += modifier
    return {'rolls': rolls, 'result': result}
