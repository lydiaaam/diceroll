# diceroll

A small Python library to simulate complex dice mechanics for tabletop games.

## Features
- Support for standard and custom dice
- Configurable roll outcomes and modifiers
- Simple probability analysis tools
- Probability and statistics computation

## Installation

```bash
pip install diceroll
```

## Basic Usage

```python
from diceroll import dice
result = dice.roll("2d6+1")
print(result)
```

## Working with Probability Tools

The `diceroll.probability` module lets you compute odds of particular outcomes:

```python
from diceroll.probability import probability_of
# Probability of rolling 8 or higher on 2d6
print(probability_of("2d6", lambda result: result >= 8))
```

## Statistical Analysis

Use the statistics module to get mean, variance, and histogram of roll outcomes:

```python
from diceroll.statistics import analyze_distribution

summary = analyze_distribution("2d6+3")
print('Mean:', summary['mean'])
print('Variance:', summary['variance'])
print('Histogram:', summary['histogram'])
```

## Command-Line Interface

The library supplies a CLI tool for quick calculations:

```bash
diceroll roll 3d8
```

## Advanced Mechanics

- Exploding dice (see `diceroll.exploding`)
- Dice pools (see `diceroll.pool`)
- Expressions and custom dice (see `diceroll.expr`)

## Testing

Run all tests with:

```bash
pytest
```
