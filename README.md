# diceroll

A small Python library to simulate complex dice mechanics for tabletop games.

## Features
- Support for standard and custom dice
- Configurable roll outcomes and modifiers
- Simple probability analysis tools
- Exploding dice mechanics
- Dice pools and advanced pool factories

## Installation

```bash
pip install diceroll
```

## Basic Usage

```python
from diceroll import dice

result = dice.roll('3d6+2')
print(f"Result: {result}")
```

## Pool Factories

You can build custom pools of dice with `pool_factory`:

```python
from diceroll.pool_factory import build_pool
pool = build_pool('4d8 + 2d4 - 1')
print(pool.roll())
```

## Exploding Dice

Add custom exploding rules using the `exploding` module:

```python
from diceroll.exploding import ExplodingRule
rule = ExplodingRule(trigger=6)

from diceroll.dice import Die
rolls = Die(6, exploding=rule).roll()
print(rolls)
```

## Probability Tools

Quick analysis for single dice expressions:

```python
from diceroll.probability import probability_of
p = probability_of('2d6', lambda x: x >= 10)
print(f"Probability of rolling 10 or more: {p:.2%}")
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.
