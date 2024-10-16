# diceroll

A small Python library to simulate complex dice mechanics for tabletop games.

## Features
- Support for standard and custom dice
- Configurable roll outcomes and modifiers
- Simple probability analysis tools

## Installation

```bash
pip install diceroll
```

## Usage

### Rolling Dice
```python
from diceroll.dice import Dice

# Roll a standard 6-sided die
dice = Dice(6)
result = dice.roll()
print(f"Rolled: {result}")
```

### Custom Dice Pools
```python
from diceroll.pool_factory import PoolFactory

# Create a dice pool for 3d6 + 2
pool = PoolFactory.from_notation('3d6 + 2')
roll_result = pool.roll()
print(f"Pool roll result: {roll_result.total}")
```

### Exploding Dice
```python
from diceroll.exploding import ExplodingDice

exp_die = ExplodingDice(6)
roll = exp_die.roll()
print(f"Exploding dice roll: {roll.value}")
```

### Probability Analysis
```python
from diceroll.probability import probability_of

# What's the chance to roll at least 15 on 3d6?
p = probability_of('3d6', lambda x: x >= 15)
print(f"Probability: {p:.2%}")
```

### Advanced Examples
#### Using PoolFactory for Complex Pools

```python
from diceroll.pool_factory import PoolFactory

# Pool with exploding dice and a modifier
pool = PoolFactory.from_notation('2d6! + 1d8 + 5')
result = pool.roll()
print(f"Total: {result.total}, Details: {result.detail}")
```

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License
MIT
