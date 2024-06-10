import random
from typing import List, Dict, Callable, Optional

class Dice:
	"""
	Represents a single die. Supports custom sides and labels.
	"""
	def __init__(self, sides: int = 6, labels: Optional[List[int]] = None):
		self.sides = sides
		self.labels = labels if labels is not None else list(range(1, sides+1))
		if len(self.labels) != self.sides:
			raise ValueError("Labels length must match number of sides.")

	def roll(self) -> int:
		return random.choice(self.labels)

class DiceRoll:
	"""
	Represents a set of dice and manages modifiers and roll outcomes.
	"""
	def __init__(self, dice_list: List[Dice], modifier: int = 0):
		self.dice_list = dice_list
		self.modifier = modifier

	def roll(self) -> List[int]:
		return [die.roll() for die in self.dice_list]

	def total(self) -> int:
		return sum(self.roll()) + self.modifier

def roll_dice(sides: int = 6, count: int = 1, modifier: int = 0) -> Dict[str, any]:
	"""
	Rolls standard dice and returns roll details and total with modifier.
	"""
	dice = [Dice(sides) for _ in range(count)]
	roller = DiceRoll(dice, modifier)
	results = roller.roll()
	total = sum(results) + modifier
	return {"results": results, "modifier": modifier, "total": total}

def analyze_probability(sides: int = 6, count: int = 1, modifier: int = 0, target: Optional[Callable[[int], bool]] = None) -> float:
	"""
	Estimates the probability of rolling a total that satisfies the given condition.
	"""
	if target is None:
		return 1.0
	simulations = 10000
	matches = 0
	for _ in range(simulations):
		roll = roll_dice(sides, count, modifier)["total"]
		if target(roll):
			matches += 1
	return matches / simulations