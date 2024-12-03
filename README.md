# diceroll

A small Python library to simulate complex dice mechanics for tabletop games.

## Features
- Support for standard (e.g., d6, d20) and custom dice
- Configurable roll outcomes and modifiers
- Simple probability analysis tools

## Installation

```bash
pip install diceroll
```

## Basic Usage

```python
from diceroll import Dice

# Roll a standard 6-sided die
d6 = Dice(6)
print(d6.roll())
```

## Custom Dice

You can define dice with custom faces:

```python
from diceroll import Dice

custom_die = Dice(faces=[1, 3, 5, 7, 9])
print(custom_die.roll())
```

## Modifiers and Pools

You can roll multiple dice and add modifiers:

```python
from diceroll.pool import DicePool

pool = DicePool('2d8 + 4')
result = pool.roll()
print(result.total)  # Sum of the dice rolls plus 4
```

## Exploding Dice

Exploding dice re-roll if the max value is hit:

```python
from diceroll.exploding import ExplodingDice

exp_die = ExplodingDice(6)
result = exp_die.roll()
print(result)
```

## Probability Analysis

Analyze the chance of rolling a target number:

```python
from diceroll.probability import probability_of

# Probability of rolling 8 or more on 2d6
prob = probability_of('2d6', target=8, comparison='>=')
print(f"Probability: {prob:.2%}")
```

---

For more details, see the API documentation and full examples in the `examples/` directory.
