def clamp(value, min_value, max_value):
    """
    Clamp a value between a minimum and maximum.
    """
    return max(min_value, min(value, max_value))


def flatten(list_of_lists):
    """
    Flatten a list of lists into a single list.
    """
    return [item for sublist in list_of_lists for item in sublist]
