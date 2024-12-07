# diceroll

A small Python library to simulate complex dice mechanics for tabletop games.

## Features
* Support for standard and custom dice
* Configurable roll outcomes and modifiers
* Simple probability analysis tools

## Installation

```bash
pip install diceroll
```

## Basic Usage

Roll a standard die:

```python
from diceroll.dice import Die

d6 = Die(6)
result = d6.roll()
print(f"Rolled a d6: {result}")
```

## Rolling Dice Pools

You can roll multiple dice as a pool:

```python
from diceroll.pool import DicePool
pool = DicePool([6, 6, 8])  # Two d6s and one d8
results = pool.roll()
print(f"Pool results: {results}")
```

## Creating Custom Dice

Dice sides can be customized:

```python
from diceroll.dice import Die
custom_die = Die(sides=["fail", "success", "success", "fail"])
print(custom_die.roll())  # Output will be 'success' or 'fail'
```

## Using Probability Analysis

```python
from diceroll.probability import ProbabilityAnalyzer
analyzer = ProbabilityAnalyzer(Die(6))
prob = analyzer.chance_of(6)  # Probability of rolling a 6 on a d6
print(f"Chance of rolling a 6: {prob}")
```

## Roll Modifiers

You can add modifiers to rolls:

```python
from diceroll.roller import Roller
roller = Roller()
result = roller.roll('2d6+3')
print(result)
```

## Reporting

Generate probability and roll reports using templates. See `diceroll/report.py` for details.

---

See the [API documentation](docs/API.md) for more details and advanced usage.
