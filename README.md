# diceroll

A small Python library to simulate complex dice mechanics for tabletop games.

## Features
- Support for standard and custom dice
- Configurable roll outcomes and modifiers
- Exploding dice mechanics
- Dice pool aggregation and factories
- Simple probability analysis tools

## Installation

```sh
pip install diceroll
```

## Basic Usage

```python
from diceroll.dice import Dice
roll = Dice('2d6+1').roll()
print(f"Rolled: {roll.result}, Details: {roll.details}")
```

## Exploding Dice Example

```python
from diceroll.exploding import ExplodingDice

# Exploding on 6 for each d6
exploding = ExplodingDice('3d6', explode_on=6)
result = exploding.roll()
print("Exploding roll result:", result.total)
print("Roll breakdown:", result.breakdown)
```

## Dice Pool Factory Example

```python
from diceroll.pool_factory import DicePoolFactory

# Create a pool where successes are 5+
pool = DicePoolFactory.from_notation('5x6d6')
res = pool.roll()
print(f"Total successes: {res.successes}")
```

## Probability Analysis Example

```python
from diceroll.probability import probability_of_outcome

# Probability that 2d6+2 is at least 10
prob = probability_of_outcome('2d6+2', lambda r: r >= 10)
print(f"Prob >= 10: {prob * 100:.2f}%")
```

## CLI Usage

Run rolls from the command line:

```sh
diceroll "2d10+3"
```

## License

MIT
