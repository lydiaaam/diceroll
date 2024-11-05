from .pool import DicePool
from .dice import StandardDie, CustomDie
from .modifiers import Modifier

class PoolFactory:
    """
    Factory for creating DicePool instances from string definitions or parameters.
    """
    @staticmethod
    def from_definition(def_str):
        """
        Create a DicePool from a string definition, e.g. '4d6 + 2'.
        Args:
            def_str (str): String definition of a dice pool.
        Returns:
            DicePool: The created DicePool instance.
        """
        # Parsing logic assumed elsewhere; stub
        pass
    
    @staticmethod
    def custom_pool(num, faces, modifiers=None):
        """
        Create a DicePool with custom dice.
        Args:
            num (int): Number of dice.
            faces (list): List of faces for the custom die.
            modifiers (list): List of Modifier instances to apply.
        Returns:
            DicePool: The created pool.
        """
        dice = [CustomDie(faces) for _ in range(num)]
        return DicePool(dice, modifiers or [])

    @staticmethod
    def standard_pool(num, sides, modifiers=None):
        """
        Create a DicePool with standard dice.
        Args:
            num (int): Number of dice.
            sides (int): Number of sides per die.
            modifiers (list): List of Modifier instances to apply.
        Returns:
            DicePool: The created pool.
        """
        dice = [StandardDie(sides) for _ in range(num)]
        return DicePool(dice, modifiers or [])
