from .pool import DicePool
from .dice import StandardDie, CustomDie
from .roller import DiceRoller
from .exceptions import DicePoolError


def create_standard_pool(num_dice: int, sides: int, *args, **kwargs) -> DicePool:
    """
    Create a DicePool containing only standard dice.

    Args:
        num_dice (int): Number of dice.
        sides (int): Number of sides on each die.
        *args, **kwargs: Passed directly to DicePool constructor.
    Returns:
        DicePool: Pool of standard dice.
    """
    dice_list = [StandardDie(sides) for _ in range(num_dice)]
    return DicePool(dice_list, *args, **kwargs)


def create_custom_pool(dice_specs, *args, **kwargs) -> DicePool:
    """
    Create a DicePool from provided die specs.

    Args:
        dice_specs (list of dict): Each dict must specify 'type', 'sides', or 'faces'.
        *args, **kwargs: Passed directly to DicePool constructor.
    Returns:
        DicePool: Pool of custom dice.
    Raises:
        DicePoolError: If invalid dice specifications are provided.
    """
    dice_list = []
    for spec in dice_specs:
        if spec.get('type') == 'standard' and 'sides' in spec:
            dice_list.append(StandardDie(spec['sides']))
        elif spec.get('type') == 'custom' and 'faces' in spec:
            dice_list.append(CustomDie(spec['faces']))
        else:
            raise DicePoolError(f"Invalid die specification: {spec}")
    return DicePool(dice_list, *args, **kwargs)
