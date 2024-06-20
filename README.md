# diceroll

A small Python library to simulate complex dice mechanics for tabletop games.

## Features
- Support for standard and custom dice (d4, d6, d20, etc., or user-defined faces)
- Configurable roll outcomes and modifiers
- Simple probability analysis tools
- **NEW:** Advantage and disadvantage mechanics

## Example usage
```python
from diceroll.dice import Dice, AdvantageRoll, DisadvantageRoll

d20 = Dice(20)
adv = AdvantageRoll(d20)
dis = DisadvantageRoll(d20)

print('Normal roll:', d20.roll())
print('Roll with advantage:', adv.roll())
print('Roll with disadvantage:', dis.roll())
```
