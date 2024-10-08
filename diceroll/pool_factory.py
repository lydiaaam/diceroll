from .pool import DicePool
from .dice import StandardDie, CustomDie

class DicePoolFactory:
    """
    Factory to easily create customizable dice pools based on config.
    """
    @staticmethod
    def create(pool_config):
        """
        Create a DicePool from a list of dice configs.
        Args:
            pool_config (list): List of dicts with keys 'type', 'sides', 'count', and optionally 'weights'.
        Returns:
            DicePool
        Example:
            pool = DicePoolFactory.create([
                {'type': 'standard', 'sides': 6, 'count': 4},
                {'type': 'custom', 'weights': [1,1,2], 'count': 2}
            ])
        """
        dice_list = []
        for die_conf in pool_config:
            die_type = die_conf.get('type', 'standard')
            if die_type == 'standard':
                die = StandardDie(die_conf['sides'])
            elif die_type == 'custom':
                die = CustomDie(die_conf['weights'])
            else:
                raise ValueError(f"Unsupported die type: {die_type}")
            for _ in range(die_conf.get('count', 1)):
                dice_list.append(die)
        return DicePool(dice_list)
