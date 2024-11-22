# diceroll

A small Python library to simulate complex dice mechanics for tabletop games.

## Features
- Support for standard and custom dice
- Configurable roll outcomes and modifiers
- Simple probability analysis tools

## Installation

```
pip install diceroll
```

## Basic Usage

Import the library and roll standard dice:

```python
from diceroll.dice import Dice

# Roll a single d20
d20 = Dice(20)
result = d20.roll()
print(result)
```

You can roll multiple dice with modifiers:

```python
from diceroll.roller import roll

# Roll 3d6+2
result = roll('3d6+2')
print(result)
```

## Custom Dice

Create a custom die with non-numeric faces:

```python
from diceroll.dice import Dice

custom_die = Dice(["Yes", "No", "Maybe"])
print(custom_die.roll())
```

## Probability Analysis

Analyze the probability of a roll outcome:

```python
from diceroll.probability import probability_of

# Probability of rolling a 10 or higher on 2d6
p = probability_of('2d6', lambda x: x >= 10)
print(f"Chance: {p*100:.1f}%")
```

## Reporting

See the API docs for more advanced usage, report templates, and statistics.

---

For detailed API documentation and advanced table-top mechanics, see the docstrings and individual module documentation.
