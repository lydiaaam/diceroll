from collections import Counter
from typing import List, Dict

class DicePool:
    """
    Represents a pool of dice, can roll multiple dice and aggregate results.
    """
    def __init__(self, dice):
        self.dice = dice  # List of Die or dice specifiers

    def roll(self) -> List[int]:
        return [d.roll() for d in self.dice]

class DicePoolSummary:
    """
    Summarizes and analyzes results from dice pool rolls.
    """
    def __init__(self, rolls: List[List[int]]):
        self.rolls = rolls

    def result_frequencies(self) -> List[Dict[int, int]]:
        """
        Returns list of Counters, one per die index, summarizing frequency.
        """
        if not self.rolls:
            return []
        num_dice = len(self.rolls[0])
        freq = [Counter() for _ in range(num_dice)]
        for result in self.rolls:
            for i, value in enumerate(result):
                freq[i][value] += 1
        return freq

    def total_sums(self) -> Dict[int, int]:
        """
        Returns a Counter for the sums of each roll across the pool.
        """
        sums = [sum(r) for r in self.rolls]
        return dict(Counter(sums))
