import re
from typing import Tuple, Optional

def parse_dice_notation(s: str) -> Optional[Tuple[int, int, int]]:
    """
    Parse a dice notation string (e.g., '3d6+2').
    Returns (num_dice, sides, modifier) or None on failure.
    """
    pattern = r'(?i)^(?P<count>\d+)d(?P<sides>\d+)(?P<mod>[+-]\d+)?$'
    match = re.match(pattern, s.strip())
    if not match:
        return None
    count = int(match.group('count'))
    sides = int(match.group('sides'))
    mod_str = match.group('mod')
    modifier = int(mod_str) if mod_str else 0
    return (count, sides, modifier)
