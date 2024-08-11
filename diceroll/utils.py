
def format_dice_result(result):
    """
    Returns a nicely formatted string representing the dice roll result.
    Args:
        result (dict): Result from a dice roll, expected to include 'total', 'rolls', and optionally 'modifiers'.
    Returns:
        str: Human-readable string summarizing the roll outcome.
    """
    total = result.get('total')
    rolls = result.get('rolls', [])
    modifiers = result.get('modifiers', [])
    rolls_str = ', '.join(str(r) for r in rolls)
    mod_str = (
        ' + '.join(f"{m['name']}({m['value']})" for m in modifiers)
        if modifiers else ''
    )
    parts = [f"Rolls: [{rolls_str}]"]
    if mod_str:
        parts.append(f"Modifiers: {mod_str}")
    parts.append(f"Total: {total}")
    return ' | '.join(parts)
