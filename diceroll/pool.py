from .dice import Dice, CustomDice
from .exceptions import InvalidDiceError
import random

class Pool:
    def __init__(self, dice_list=None):
        self.dice_list = dice_list if dice_list is not None else []

    def add_dice(self, dice):
        if not isinstance(dice, (Dice, CustomDice)):
            raise InvalidDiceError('Element is not a dice')
        self.dice_list.append(dice)

    def roll(self):
        results = []
        for dice in self.dice_list:
            # Corrected calculation for custom dice counting
            if hasattr(dice, 'count') and hasattr(dice, 'sides'):
                # For standard Dice and CustomDice
                for _ in range(getattr(dice, 'count', 1)):
                    results.append(dice.roll())
            else:
                results.append(dice.roll())
        return results