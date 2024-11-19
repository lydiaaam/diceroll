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
d6 = Dice(6)
result = d6.roll()
print(f'Rolled: {result}')
```

### Probability Analysis
```python
from diceroll.probability import probability_of_total

# Probability of rolling a total >= 10 on 3d6
p = probability_of_total(dice=[6, 6, 6], target=10, comparison='>=')
print(f'Probability: {p:.2%}')
```

## License
MIT
