from .pool import DicePool
from .dice import Dice, CustomDice
from .parser import parse_dice_notation


def make_pool(notation, **kwargs):
    """
    Create a DicePool instance from a dice notation string.

    Args:
        notation (str): Dice notation string (e.g., "4d6", "2d10+1").
        **kwargs: Additional keyword arguments passed to DicePool.

    Returns:
        DicePool: Configured DicePool object.
    """
    dice_objects, modifiers = parse_dice_notation(notation)
    # modifiers is usually a list, empty if none
    return DicePool(dice_objects, modifiers=modifiers, **kwargs)


def custom_pool(dice_specs, modifiers=None, **kwargs):
    """
    Create a DicePool using custom dice definitions.

    Args:
        dice_specs (list): List of dicts containing 'faces', 'count', and optionally 'weights'.
        modifiers (list, optional): List of modifier callables or objects. Default is None.
        **kwargs: Additional keyword arguments passed to DicePool.

    Returns:
        DicePool: Pool of custom dice.
    """
    dice_objects = []
    for spec in dice_specs:
        # Each spec must define number of faces and dice count
        count = spec.get('count', 1)
        faces = spec['faces']
        weights = spec.get('weights')
        for _ in range(count):
            # Add an instance of CustomDice for each die requested
            dice_objects.append(CustomDice(faces, weights=weights))
    return DicePool(dice_objects, modifiers=modifiers or [], **kwargs)
