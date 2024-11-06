from typing import List

def flatten(lst: List) -> List:
    """Flatten a nested list into a single list."""
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def safe_int(val, default=0):
    """Safely cast value to int, returning default if invalid."""
    try:
        return int(val)
    except (ValueError, TypeError):
        return default
