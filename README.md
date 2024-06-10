# diceroll

A small Python library to simulate complex dice mechanics for tabletop and prototyping games. Supports standard/custom dice, roll modifiers, and simple probability analysis.

## Installation

Clone the repository, then install dependencies:

```
pip install -r requirements.txt
```

Or install the package locally:

```
pip install .
```

## Usage Example

```
from diceroll import Dice, DiceRoll, roll_dice, analyze_probability

# Roll 3 standard 6-sided dice with a +2 modifier
outcome = roll_dice(sides=6, count=3, modifier=2)
print(outcome)  # {"results": [x, y, z], "modifier": 2, "total": ...}

# Create custom dice (8 sides labeled 0-7)
custom_die = Dice(sides=8, labels=list(range(8)))
custom_roller = DiceRoll([custom_die, custom_die], modifier=1)
print(custom_roller.roll())

# Analyze chance to roll 15 or more with 4d6 + 3
prob = analyze_probability(sides=6, count=4, modifier=3, target=lambda t: t >= 15)
print(f"Probability of 15+: {prob:.2%}")
```

## Features
- Standard and custom dice
- Configurable roll outcomes and modifiers
- Simple probability analysis tools

Pull requests and feedback welcome!