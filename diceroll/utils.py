def flatten_dice_pools(pools):
    """
    Flattens a list of dice pools into a single list of dice.
    """
    result = []
    for pool in pools:
        result.extend(pool.dice)
    return result

def filter_custom_dice(dice_list):
    """
    Returns only dice that are custom from the provided dice list.
    """
    return [die for die in dice_list if getattr(die, 'custom', False)]
